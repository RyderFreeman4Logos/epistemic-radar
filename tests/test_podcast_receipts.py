import json
import unittest
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory

from blake3 import blake3

from tools.podcast_receipts import pairs


def receipt(stage, content, translation=None):
    label = (stage + " (1/1)").encode()
    variant = blake3(label + b"\0" + blake3(content).hexdigest().encode()).hexdigest()
    result = {"variant": variant, "delivered": True, "filename": "talk.md"}
    if translation:
        result["translation"] = translation
    return result


class PodcastReceiptsTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.data = Path(temp.name).resolve()
        self.bot = self.data / "telegram/bots/1"
        (self.bot / "jobs").mkdir(parents=True)
        self.rev = self.data / "episodes/Talk/r2"
        self.translated = self.rev / "translations/zh/t3/transcript.md"
        self.translated.parent.mkdir(parents=True)
        self.original = b"# Talk\r\n\r\nTest.\r\n"
        self.chinese = "中文。\n".encode()
        (self.rev / "transcript.original.md").write_bytes(self.original)
        self.translated.write_bytes(self.chinese)
        self.sent = [
            receipt("Talk r2 Transcript", self.original),
            receipt("Talk r2/t3 Translation", self.chinese),
        ]

    def save(self, name, sent=None, **fields):
        job = {
            "chat": -200,
            "title": "Talk",
            "sent": self.sent if sent is None else sent,
            "requester": "private",
            **fields,
        }
        (self.bot / "jobs" / f"{name}.json").write_text(json.dumps(job))

    def read(self):
        return list(pairs(self.data, self.bot, -200))

    def test_group_and_successful_receipts_only_including_legacy_and_repeats(self):
        self.save("a", chat=200, title="private")
        self.save("b", chat=-201, title="elsewhere")
        self.save("c", swap={"language": "zh"}, title="swap")
        self.save(
            "d",
            sent=[self.sent[0], dict(self.sent[1], delivered=False)],
            title="partial",
        )
        self.save(
            "e", status="Failed", title=""
        )  # Audio failed after both files arrived.
        self.save("f", title="repeat")
        self.assertEqual(self.read(), [("Talk", "en-zh", self.original, self.chinese)])
        with self.assertRaises(ValueError):
            list(pairs(self.data, self.bot, 200))

    def test_upload_same_language_uses_only_asr_header(self):
        self.sent[1]["translation"] = "zh.hymt-r2-t3-123"
        self.save("audio", upload={"episode": "Talk"})
        raw = self.rev / "part-0000/asr.raw.json"
        raw.parent.mkdir()
        raw.write_bytes(b'{"language_code": "zho", "words": [' + b" " * 1000)
        self.assertEqual(self.read(), [("Talk", "zh-zh", self.original, self.chinese)])
        raw.write_bytes(b'{"text":"language_code: zho"}')
        self.assertEqual(self.read()[0][1], "en-zh")

    def test_asr_language_precedes_plan_then_falls_back_to_body(self):
        original = (
            "# English title\n\nSource: Example\n\n## Full transcript\n\n"
            "中文原稿。\n\nEND OF TRANSCRIPT | Episode: Talk\n"
        ).encode()
        (self.rev / "transcript.original.md").write_bytes(original)
        self.save(
            "episode", sent=[receipt("Talk r2 Transcript", original), self.sent[1]]
        )
        self.assertEqual(self.read(), [("Talk", "zh-zh", original, self.chinese)])
        (self.rev / "plan.json").write_text('{"settings":{"language":"eng"}}')
        self.assertEqual(self.read()[0][1], "en-zh")
        raw = self.rev / "part-0000/asr.raw.json"
        raw.parent.mkdir()
        raw.write_bytes(b'{"language_code":"cmn"}')
        self.assertEqual(self.read()[0][1], "zh-zh")
        other = self.rev / "part-0001/asr.raw.json"
        other.parent.mkdir()
        other.write_bytes(b'{"language_code":"eng"}')
        self.assertEqual(self.read()[0][1], "zh-zh")

    def test_document_auto_direction_and_explicit_same_language(self):
        exports = self.bot / "documents/doc/exports"
        exports.mkdir(parents=True)
        (exports / "note.original.md").write_bytes(self.chinese)
        (exports / "note.zh.hymt-v1.md").write_bytes(self.chinese)
        sent = [
            receipt("Document export Transcript", self.chinese),
            receipt("Document export Translation", self.chinese, "zh.hymt-abc"),
        ]
        for options, direction in (
            ({"to": "auto"}, "en-zh"),
            ({"to": "zh"}, "zh-zh"),
            ({}, "zh-zh"),
        ):
            with self.subTest(options=options):
                self.save(
                    "doc", sent=sent, document={"name": "note.txt", "options": options}
                )
                self.assertEqual(
                    self.read(), [("Talk", direction, self.chinese, self.chinese)]
                )

    def test_bad_or_absent_title_never_drops_or_changes_verified_bytes(self):
        for title in ("/home/private/file", "line\nbreak", 123, "\ud800", ""):
            with self.subTest(title=repr(title)):
                self.save("episode", title=title)
                self.assertEqual(
                    self.read(), [("Talk", "en-zh", self.original, self.chinese)]
                )
        original = b"Plain text.\r\n"
        (self.rev / "transcript.original.md").write_bytes(original)
        self.save(
            "episode",
            title="",
            sent=[receipt("Talk r2 Transcript", original), self.sent[1]],
        )
        self.assertEqual(self.read(), [("未命名文稿", "en-zh", original, self.chinese)])

    def test_document_is_scoped_to_its_job_and_does_not_need_an_episode(self):
        exports = self.bot / "documents/doc/exports"
        exports.mkdir(parents=True)
        (exports / "note.original.md").write_bytes(self.chinese)
        (exports / "note.en.abc.hymt-v1.md").write_bytes(self.original)
        sent = [
            receipt("Document export Transcript", self.chinese),
            receipt("Document export Translation", self.original, "en.hymt-abc"),
        ]
        self.save("another", sent=sent, title="wrong", document={"name": "wrong.txt"})
        self.save("doc", sent=sent, title="", document={"name": "笔记.txt"})
        stderr = StringIO()
        with redirect_stderr(stderr):
            self.assertEqual(
                self.read(), [("笔记", "zh-en", self.chinese, self.original)]
            )
        self.assertIn("Skipped 1 ", stderr.getvalue())

    def test_unverified_jobs_do_not_block_others_or_leak_details(self):
        self.save(
            "a", sent=[self.sent[0], receipt("Talk r1/t3 Translation", self.chinese)]
        )
        self.save(
            "b", sent=[self.sent[0], receipt("Talk r2/t3 Translation", b"tampered")]
        )
        self.save(
            "d", sent=[self.sent[0], dict(self.sent[1], translation="en.hymt-123")]
        )
        self.save("e")
        stderr = StringIO()
        with redirect_stderr(stderr):
            self.assertEqual(
                self.read(), [("Talk", "en-zh", self.original, self.chinese)]
            )
        self.assertEqual(stderr.getvalue(), "Skipped 3 unverified podcast job(s)\n")

    def test_symlinked_job_is_ignored(self):
        self.save("source")
        job = self.bot / "jobs/source.json"
        target = self.data / "copy.json"
        job.rename(target)
        job.symlink_to(target)
        with redirect_stderr(StringIO()):
            self.assertEqual(self.read(), [])

    def test_matching_bytes_through_symlink_are_rejected(self):
        self.save("episode")
        original_dir = self.translated.parent
        elsewhere = self.data / "elsewhere"
        original_dir.rename(elsewhere)
        original_dir.symlink_to(elsewhere)
        with redirect_stderr(StringIO()):
            self.assertEqual(self.read(), [])
