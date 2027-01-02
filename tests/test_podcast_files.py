import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from blake3 import blake3

from tools.podcast_files import RELEASE, REPO, Delivery, upload


class PodcastFileTest(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()

    def test_release_idempotent_and_digest_checked(self):
        assets = []
        calls = []

        def fake(*args):
            if args[0] == "repo":
                return json.dumps(
                    {
                        "nameWithOwner": REPO,
                        "visibility": "PUBLIC",
                        "defaultBranchRef": {"name": "main"},
                    }
                )
            tag = "podcast-audio-001"
            release = {"tag_name": tag, "id": 1, "draft": False}
            if args[:2] == ("release", "create"):
                calls.append("create")
                self.assertIn("--latest=false", args)
            elif args[:2] == ("release", "upload"):
                calls.append("upload")
                self.assertEqual(args[2], tag)
                for filename in args[3:-2]:
                    path = Path(filename)
                    import hashlib

                    sha = hashlib.sha256(path.read_bytes()).hexdigest()
                    self.assertEqual(path.name, sha + ".mp3")
                    assets.append(
                        {
                            "name": path.name,
                            "state": "uploaded",
                            "digest": "sha256:" + sha,
                        }
                    )
            elif "/assets?" in args[-1]:
                return json.dumps([assets])
            elif "/tags/" in args[-1]:
                return json.dumps(release)
            else:
                return json.dumps([[release] if calls else []])

        path = self.root / "private.mp3"
        path.write_bytes(b"sample")
        item = Delivery(
            "audio-translated", "program", "1/1", path, blake3(b"sample").hexdigest()
        )
        files = {1: item, 2: item}
        with patch("tools.podcast_files._gh", fake):
            links = upload(files)
            self.assertEqual(links[1], links[2])
            self.assertTrue(links[1].startswith(RELEASE + "podcast-audio-001/"))
            self.assertEqual(upload(files), links)
            self.assertEqual(calls, ["create", "upload"])
            another = self.root / "another.mp3"
            another.write_bytes(b"different")
            alt = Delivery(
                "audio-translated",
                "program",
                "1/1",
                another,
                blake3(b"different").hexdigest(),
            )

            def interrupted(*args):
                if args[:2] == ("release", "upload"):
                    raise OSError("offline")
                return fake(*args)

            with patch("tools.podcast_files._gh", interrupted):
                self.assertEqual(upload({0: alt, **files}, partial=True), links)
            path.write_bytes(b"changed")
            with self.assertRaises(ValueError):
                upload(files)
            path.write_bytes(b"sample")
            assets[0]["digest"] = "invalid"
            with self.assertRaises(ValueError):
                upload(files)

    def test_interrupted_attachment_does_not_block_other_deliveries(self):
        from tools.podcast_files import digest

        name = digest(b"interrupted") + ".mp3"
        old, new = "podcast-audio-001", "podcast-audio-002"
        prior = digest(b"verified") + ".mp3"
        releases = [{"id": 1, "tag_name": old, "draft": False}]
        assets = {
            1: [
                {"name": name, "state": "starter"},
                {"name": prior, "state": "uploaded", "digest": "sha256:" + prior[:-4]},
            ],
            2: [],
        }

        def fake(*args):
            if args[0] == "repo":
                return json.dumps(
                    {
                        "nameWithOwner": REPO,
                        "visibility": "PUBLIC",
                        "defaultBranchRef": {"name": "main"},
                    }
                )
            if args[:2] == ("release", "create"):
                self.assertEqual(args[2], new)
                releases.append({"id": 2, "tag_name": new, "draft": False})
            elif args[:2] == ("release", "upload"):
                self.assertEqual(args[2], new)
                self.assertEqual([Path(x).name for x in args[3:-2]], [name])
                assets[2].append(
                    {"name": name, "state": "uploaded", "digest": "sha256:" + name[:-4]}
                )
            elif "/assets?" in args[-1]:
                return json.dumps([assets[int(args[-1].split("/")[-2])]])
            elif "/tags/" in args[-1]:
                return json.dumps(
                    next(r for r in releases if args[-1].endswith(r["tag_name"]))
                )
            else:
                return json.dumps([releases])

        items = {}
        for i, raw in enumerate([b"interrupted", b"verified"]):
            path = self.root / f"{i}.mp3"
            path.write_bytes(raw)
            items[i] = Delivery(
                "audio-source", "sample", "1/1", path, blake3(raw).hexdigest()
            )
        with patch("tools.podcast_files._gh", fake):
            for _ in range(2):
                self.assertEqual(
                    upload(items),
                    {0: f"{RELEASE}{new}/{name}", 1: f"{RELEASE}{old}/{prior}"},
                )
        self.assertEqual(len(releases), 2)
        self.assertEqual(assets[1][0]["state"], "starter")


class DeliveryTest(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        self.data = self.root / "data"
        self.bot = self.data / "telegram/bots/1"
        self.jobs = self.bot / "jobs"
        self.jobs.mkdir(parents=True)
        self.ep = self.data / "episodes/test"
        self.rev = self.ep / "r1"
        self.edition = self.rev / "translations/zh/t1"
        self.edition.mkdir(parents=True)
        self.sent = []

    def delivered(self, label, path, raw, delivered=True):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
        variant = blake3(
            label.encode() + b"\0" + blake3(raw).hexdigest().encode()
        ).hexdigest()
        self.sent.append(
            {
                "delivered": delivered,
                "variant": variant,
                "filename": "name",
                "file_id": "keep-private",
            }
        )

    def save(self, name="a", **changes):
        job = {
            "title": "Episode [1]",
            "grant_revision": "test/r1",
            "chat": -3,
            "sent": self.sent,
            **changes,
        }
        (self.jobs / f"{name}.json").write_text(json.dumps(job))

    def test_verified_only_including_swaps_resends_and_split(self):
        from tools.podcast_files import deliveries

        self.delivered(
            "test r1 Transcript (1/1)", self.rev / "transcript.original.md", b"hi"
        )
        self.delivered(
            "test r1 EnglishSubtitle (1/1)",
            self.edition / "subtitles/en.srt",
            b"caption",
        )
        self.delivered(
            "test r1/t1 Speech (1/1) · Swapped voices",
            self.edition / "swapped/key/song.mp3",
            b"voice",
        )
        self.delivered(
            "test r1 OriginalAudio (1/1)", self.ep / "download/src.m4a", b"track", False
        )
        parts = self.data / "telegram/audio/abc/files"
        for i, content in enumerate([b"1", b"2"]):
            self.delivered(
                f"test r1/t1 Speech ({i + 1}/2)", parts / f"part-{i:04d}.mp3", content
            )
        (parts / "manifest.json").write_text(
            json.dumps(
                {"ext": "mp3", "hashes": [blake3(s).hexdigest() for s in (b"1", b"2")]}
            )
        )
        self.save(chat=99)
        self.save("b", chat=-4)
        self.assertEqual(deliveries(self.data, self.bot, -3), {})
        self.save("c")
        self.save("d")
        found = deliveries(self.data, self.bot, -3)
        self.assertEqual(
            sorted(item.category for item in found.values()),
            [
                "audio-swapped",
                "audio-translated",
                "audio-translated",
                "originals",
                "subtitles-en",
            ],
        )
        self.assertEqual(deliveries(self.data, self.bot, -3, found.keys()), {})
        self.save("e", status="Done")
        self.assertEqual(len(deliveries(self.data, self.bot, -3)), 6)
        (parts / "part-0000.mp3").write_bytes(b"changed")
        intact = list(deliveries(self.data, self.bot, -3).values())
        self.assertEqual(
            sorted((f.category, f.part) for f in intact),
            [
                ("audio-source", "1/1"),
                ("audio-swapped", "1/1"),
                ("audio-translated", "2/2"),
                ("originals", "1/1"),
                ("subtitles-en", "1/1"),
            ],
        )
        (parts / "part-0000.mp3").unlink()
        self.assertEqual(len(deliveries(self.data, self.bot, -3)), 5)
        alt = parts.parents[1] / "retry/files"
        alt.mkdir(parents=True)
        (alt / "manifest.json").write_bytes((parts / "manifest.json").read_bytes())
        (alt / "part-0000.mp3").write_bytes(b"1")
        self.assertEqual(len(deliveries(self.data, self.bot, -3)), 6)

    def test_legacy_jobs_without_transcript_or_translation_cache(self):
        from tools.podcast_files import deliveries

        self.edition.rmdir()
        self.delivered(
            "test r1 ChineseSubtitle (1/1)", self.rev / "subtitles/zh.srt", b"caption"
        )
        self.save("subtitle", grant_revision="")
        self.sent.clear()
        self.delivered(
            "test r1 OriginalAudio (1/1)", self.ep / "download/track.m4a", b"sound"
        )
        self.delivered(
            "test r1 Transcript (1/1)", self.ep / "delivery/transcript.md", b"copy"
        )
        (self.rev / "transcript.original.md").symlink_to(
            self.ep / "delivery/transcript.md"
        )
        self.save("legacy", grant_revision=None)
        with patch("tools.podcast_files._originals", return_value={}) as originals:
            result = deliveries(self.data, self.bot, -3)
            originals.assert_called_once_with(self.data)
        self.assertEqual(
            sorted(f.category for f in result.values()),
            ["audio-source", "originals", "subtitles-zh"],
        )
        self.assertTrue(all(not f.path.is_symlink() for f in result.values()))

    def test_only_approved_speech_from_verification_sibling(self):
        from tools.podcast_files import deliveries

        request = self.edition / ("edge-verified-v1-" + "b" * 64) / "request.json"
        self.delivered(
            "test r1/t1 Speech (1/1)", self.ep / "delivery/verified.mp3", b"speech"
        )
        self.delivered(
            "test r1/t1 Speech (1/1)", request.parent / "candidate.mp3", b"private"
        )
        self.delivered(
            "test r1 Transcript (1/1)", self.rev / "transcript.original.md", b"private"
        )
        fields = {
            "verification_sibling": True,
            "verification_request": str(request),
            "grant_revision": "",
        }
        self.save(**fields)
        self.assertFalse(deliveries(self.data, self.bot, -3))
        self.save(**fields, verify_edge=True, asr_preview=True)
        self.assertFalse(deliveries(self.data, self.bot, -3))
        self.save(**fields, verify_edge=True)
        result = list(deliveries(self.data, self.bot, -3).values())
        self.assertEqual([item.read() for item in result], [b"speech"])

    def test_manual_swap_pin_and_dub_scope(self):
        from tools.podcast_files import deliveries

        self.delivered(
            "test r1/t1 Speech (1/1) · Swapped voices",
            self.edition / "swapped/key/song.mp3",
            b"swap",
        )
        pin = {"episode": "test", "language": "zh", "revision": 1, "generation": 1}
        self.save(swap={**pin, "generation": 2})
        self.assertFalse(deliveries(self.data, self.bot, -3))
        self.save(swap=pin)
        self.assertEqual(len(deliveries(self.data, self.bot, -3)), 1)
        self.sent.clear()
        bundle = "a" * 64
        raw = json.dumps(
            {
                "chat": -3,
                "topic": 4,
                "episode": "test",
                "language": "zh",
                "revision": 1,
                "filename": "dub.mp3",
                "bundle": bundle,
            }
        ).encode()
        approval = blake3(raw).hexdigest()
        source = self.ep / "dubbing-delivery" / (approval + ".json")
        source.parent.mkdir()
        source.write_bytes(raw)
        self.delivered(
            f"test r1-zh-{approval} DubbedSpeech (1/1)",
            self.rev / "dubbing" / bundle / "dub.mp3",
            b"voice",
        )
        dub = {"episode": "test", "approval": approval}
        self.save(dub=dub, topic=5)
        self.assertFalse(deliveries(self.data, self.bot, -3))
        self.save(dub=dub, topic=4)
        self.assertEqual(
            [d.category for d in deliveries(self.data, self.bot, -3).values()],
            ["audio-dubbed"],
        )
        source.write_bytes(raw + b" ")
        self.assertFalse(deliveries(self.data, self.bot, -3))

    @patch("tools.podcast_files.upload")
    def test_archive_retention_classification_and_unchanged_replay(self, upload):
        from tools.podcast_files import write_files

        self.delivered(
            "test r1 Transcript (1/1)", self.rev / "transcript.original.md", b"hi"
        )
        self.delivered(
            "test r1 ChineseSubtitle (1/1)",
            self.edition / "subtitles/zh.srt",
            b"caption\r\n",
        )
        self.delivered(
            "test r1/t1 Speech (1/1)", self.edition / "audio-trial/file.mp3", b"voice"
        )
        self.save(title="https://example.test/path?key=keep-private")
        upload.side_effect = lambda items, **kwargs: {
            k: RELEASE + "podcast-audio-001/test.mp3" for k in items
        }
        a, b = self.root / "first", self.root / "next"
        output = a / "podcasts"
        transcript = output / ("b" * 64) / "en.md"
        transcript.parent.mkdir(parents=True)
        transcript.write_bytes(b"hi")
        write_files(self.data, self.bot, -3, output, a / "manifest", None)
        files = a / "podcast-files"
        self.assertIn("../../podcasts/", (files / "originals/README.md").read_text())
        self.assertIn(RELEASE, (files / "audio-translated/README.md").read_text())
        self.assertEqual(
            next((files / "subtitles-zh").glob("*.srt")).read_bytes(), b"caption\r\n"
        )
        self.assertFalse(list(files.rglob("*.mp3")))
        self.assertNotIn(
            "keep-private", str([p.read_text() for p in files.rglob("*.md")])
        )
        (b / "podcasts").mkdir(parents=True)
        (self.jobs / "a.json").unlink()
        write_files(self.data, self.bot, -3, b / "podcasts", b / "manifest", output)
        upload.assert_called_with({}, partial=True)
        for p in files.rglob("README.md"):
            self.assertEqual(p.read_bytes(), (b / p.relative_to(a)).read_bytes())

    @patch("tools.podcast_files.upload")
    def test_numeric_segment_order(self, upload):
        from tools.podcast_files import write_files

        parts = self.data / "telegram/audio/long/files"
        hashes = []
        for i in range(10):
            raw = str(i).encode()
            hashes.append(blake3(raw).hexdigest())
            self.delivered(
                f"test r1/t1 Speech ({i + 1}/10)", parts / f"part-{i:04d}.mp3", raw
            )
        (parts / "manifest.json").write_text(
            json.dumps({"ext": "mp3", "hashes": hashes})
        )
        self.save()
        upload.side_effect = lambda items, **kwargs: {
            k: RELEASE + "podcast-audio-001/" + k + ".mp3" for k in items
        }
        write_files(
            self.data,
            self.bot,
            -3,
            self.root / "podcasts",
            self.root / "manifest",
            None,
        )
        rows = (
            (self.root / "podcast-files/audio-translated/README.md")
            .read_text()
            .splitlines()
        )
        segments = [
            row.split("第 ")[1].split("/")[0] for row in rows if row.startswith("- ")
        ]
        self.assertEqual([int(segment) for segment in segments], list(range(1, 11)))

    def test_recovered_and_document_receipts_must_match(self):
        from tools.podcast_files import deliveries

        self.delivered(
            "test r1 Transcript (1/1)",
            self.rev / "transcript.original.md",
            b"lost",
            False,
        )
        self.save(status="Done", grant_revision="")
        (self.rev / "transcript.original.md").write_bytes(b"new")
        restored = (
            self.root
            / "epistemic-radar/podcast-recovered"
            / (self.sent[0]["variant"] + ".md")
        )
        restored.parent.mkdir(parents=True)
        with patch.dict("os.environ", {"XDG_STATE_HOME": str(self.root)}):
            restored.write_bytes(b"not-delivered")
            self.assertFalse(deliveries(self.data, self.bot, -3))
            restored.write_bytes(b"lost")
            self.assertEqual(len(deliveries(self.data, self.bot, -3)), 1)
        self.sent.clear()
        self.delivered(
            "Document export OriginalAudio (1/1)",
            self.bot / "documents/doc/exports/talk.mp3",
            b"sound",
        )
        self.save("other", document={"name": "talk"})
        self.assertFalse(deliveries(self.data, self.bot, -3))
        self.save("doc", document={"name": "talk"})
        self.assertEqual(len(deliveries(self.data, self.bot, -3)), 1)
