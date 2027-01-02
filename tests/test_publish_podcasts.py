import fcntl
import shutil
import subprocess
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory


class PodcastPublisherTest(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        self.state = self.root / "epistemic-radar"
        self.checkout = self.state / "podcasts-publish"
        self.remote = self.root / "origin.git"
        self.env = {
            "HOME": str(self.root),
            "PATH": f"{self.root}:/usr/bin:/bin",
            "XDG_STATE_HOME": str(self.root),
            "GIT_ALLOW_PROTOCOL": "file",
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_CONFIG_GLOBAL": "/dev/null",
            "GIT_AUTHOR_NAME": "Test",
            "GIT_AUTHOR_EMAIL": "test@example.com",
            "GIT_COMMITTER_NAME": "Test",
            "GIT_COMMITTER_EMAIL": "test@example.com",
        }
        self.git(self.root, "init", "-b", "main", "peer")
        self.git(self.root / "peer", "commit", "--allow-empty", "-m", "start")
        self.git(self.root, "clone", "--bare", "peer", str(self.remote))
        self.git(self.root, "clone", str(self.remote), str(self.checkout))
        self.script = self.root / "tools" / "publish-podcasts.sh"
        self.script.parent.mkdir()
        shutil.copy(
            Path(__file__).resolve().parents[1] / "tools" / self.script.name,
            self.script,
        )
        (self.root / "gh").write_text(
            '#!/bin/sh\necho "RyderFreeman4Logos/epistemic-radar/${DEST:-PUBLIC/main}"\n'
        )
        (self.root / "git").write_text("""#!/bin/sh
if [ "$1 $2" = 'remote get-url' ]; then
    echo https://github.com/RyderFreeman4Logos/epistemic-radar.git
    if [ "$3" = --push ] && [ -n "$BAD_PUSH" ]; then echo other; fi
    exit 0
fi
if [ "$1" = push ] && [ -n "$FAIL_PUSH" ]; then exit 1; fi
exec /usr/bin/git "$@"
""")
        for command in ("gh", "git"):
            (self.root / command).chmod(0o755)
        self.script.with_name("sync_podcasts.py").write_text("""
import hashlib, os, subprocess, sys
from pathlib import Path

output = Path(sys.argv[sys.argv.index('--output') + 1])
manifest = Path(sys.argv[sys.argv.index('--manifest') + 1])
episode = output / ('a' * 64)
episode.mkdir(parents=True, exist_ok=True)
with manifest.open('w') as stream:
    for path in (output / 'README.md', episode / 'en.md', episode / 'zh.md', episode / 'translation.zh.md'):
        path.write_text(path.name)
        print(hashlib.sha256(path.read_bytes()).hexdigest(), path.relative_to(output.parent), sep='  ', file=stream)
if os.getenv('FILES'):
    files = output.parent / 'podcast-files'
    sub = files / 'subtitles-zh'
    sub.mkdir(parents=True)
    with manifest.open('a') as stream:
        for path in [files / 'README.md', sub / 'README.md', sub / ('f'*64 + os.getenv('FILES'))]:
            path.write_text(path.name)
            print(hashlib.sha256(path.read_bytes()).hexdigest(), path.relative_to(output.parent), sep='  ', file=stream)
if os.getenv('TAMPER'):
    (episode / 'en.md').write_text('private')
if os.getenv('ROLL'):
    Path('peer/timeline').write_text('updated')
    subprocess.run(['git', '-C', 'peer', 'add', 'timeline'], check=True)
    subprocess.run(['git', '-C', 'peer', 'commit', '-m', 'rolling'], check=True)
    subprocess.run(['git', '-C', 'peer', 'push', '../origin.git', 'main'], check=True)
""")

    def git(self, cwd, *args):
        return subprocess.check_output(
            ["git", *args], cwd=cwd, env=self.env, text=True, stderr=subprocess.PIPE
        ).strip()

    def publish(self, success=True, **env):
        result = subprocess.run(
            [self.script],
            check=False,
            cwd=self.root,
            env=self.env | env,
            capture_output=True,
            text=True,
            timeout=10,
        )
        self.assertEqual(result.returncode == 0, success, result.stderr)

    def test_retry_on_rolling_main_and_no_duplicate(self):
        self.publish(success=False, FAIL_PUSH="1")
        self.assertEqual(
            self.git(self.checkout, "rev-parse", "HEAD"),
            self.git(self.remote, "rev-parse", "HEAD"),
        )
        self.assertEqual(self.git(self.checkout, "status", "--porcelain"), "")
        self.publish(ROLL="1")
        self.assertEqual(self.git(self.remote, "show", "HEAD:timeline"), "updated")
        self.publish()
        self.assertEqual(
            self.git(self.remote, "log", "--format=%s"),
            "Publish bilingual podcast transcripts\nrolling\nstart",
        )
        self.assertEqual(self.git(self.checkout, "status", "--porcelain"), "")
        self.assertEqual(
            len(
                self.git(
                    self.remote, "ls-tree", "-r", "HEAD", "--", "podcasts"
                ).splitlines()
            ),
            4,
        )

    def test_refuse_unverified_files_and_destinations(self):
        for setting in ({"BAD_PUSH": "1"}, {"DEST": "PRIVATE/main"}, {"TAMPER": "1"}):
            self.publish(success=False, **setting)
        (self.checkout / "private").write_text("local")
        self.git(self.checkout, "add", "private")
        self.publish(success=False)
        self.assertEqual(self.git(self.checkout, "show", ":private"), "local")
        self.assertEqual(self.git(self.remote, "log", "--format=%s"), "start")

    def test_same_shaped_unlisted_file_is_never_published(self):
        path = Path("podcasts") / ("a" * 64) / "translation.en.md"
        (self.checkout / path).parent.mkdir(parents=True)
        (self.checkout / path).write_text("local")
        self.git(self.checkout, "add", path)
        self.publish(success=False)
        self.assertEqual(self.git(self.remote, "log", "--format=%s"), "start")
        self.git(self.checkout, "restore", "--staged", "--", path)
        self.publish()
        self.assertEqual(self.git(self.remote, "ls-tree", "HEAD", "--", path), "")
        self.assertEqual((self.checkout / path).read_text(), "local")

    def test_exclusive_generation_and_symlink_rejection(self):
        output = self.checkout / "podcasts"
        with (self.state / "podcasts-publish.lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            self.publish()
            self.assertFalse(output.exists())
        output.mkdir()
        (output / ("a" * 64)).symlink_to(self.root)
        self.publish(success=False)
        self.assertFalse((self.root / "en.md").exists())

    def test_waits_for_timeline_lock_and_reports_timeout(self):
        # Exercise the timeout branch without waiting for a full timeline replay.
        hook = self.root / "flock"
        hook.write_text("""#!/bin/sh
if [ "$1" = "-w" ]; then
    test "$2" -ge 1800 && touch "$HOME/waited"
    exit 1
fi
exec /usr/bin/flock "$@"
""")
        hook.chmod(0o755)
        with (self.state / "publish.lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            self.publish(success=False, FILES=".srt")
            self.assertTrue((self.root / "waited").is_file())
            self.assertFalse((self.checkout / "podcast-files").exists())
        self.publish(FILES=".srt")
        self.assertTrue((self.checkout / "podcast-files/README.md").is_file())

    def test_only_scoped_deliveries_are_staged(self):
        self.publish(success=False, FILES=".json")
        self.publish(success=False, FILES=".mp3")
        self.publish(FILES=".srt")
        self.publish(FILES=".srt")
        self.assertEqual(self.git(self.checkout, "rev-list", "--count", "HEAD"), "2")
        self.assertEqual(
            len(
                self.git(
                    self.remote, "ls-tree", "-r", "HEAD", "--", "podcast-files"
                ).splitlines()
            ),
            3,
        )
        (self.checkout / "podcast-files/audio-source").symlink_to(self.root)
        self.publish(success=False, FILES=".srt")
