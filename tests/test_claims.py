import io
import json
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from tools import claims

SAMPLES = Path(__file__).resolve().parents[1] / "docs/claims"


def sample(name="example"):
    return json.loads((SAMPLES / f"{name}.json").read_bytes())


def items(view):
    return {row["key"]: row for row in view["items"]}


class ClaimsTest(unittest.TestCase):
    def test_forecast_source_and_instant(self):
        src = sample("milton")
        self.assertFalse(src["synthetic"])
        early = items(claims.review(src, as_of="2024-10-07T02:00:00-07:00"))
        self.assertEqual(list(early), ["nhc4@1", "obs8@1", "nhc8@1"])
        self.assertEqual(early["nhc8@1"]["change"], {"amount": 25, "unit": "kt"})
        self.assertTrue(early["nhc8@1"]["late"])
        self.assertEqual(claims.review(src, as_of="2024-10-07", clock="archive")["items"], [])
        self.assertEqual(list(items(claims.review(src, as_of="2024-10-06"))), ["nhc4@1"])
        latest = items(claims.review(src))["nhc9@1"]
        self.assertEqual(latest["change"], {"amount": 20, "unit": "kt"})
        self.assertIn("009.shtml", latest["url"])
        self.assertIn("08/0600Z", latest["locator"])

    def test_time_travel_late_arrival_and_no_future_information(self):
        src = sample()
        public = items(claims.review(src, author="甲", topic="jobs", as_of="2026-01-03"))
        self.assertEqual(public["up@1"]["change"], {"amount": 25, "unit": "pp"})
        old = claims.review(src, author="甲", topic="jobs", as_of="2026-01-03", clock="archive")
        self.assertEqual(list(items(old)), ["start@1", "report@1"])
        self.assertEqual(old["responses"][0]["unknown"], "no_response")
        self.assertNotIn("45%", claims.markdown(old))
        self.assertNotIn("撤回", claims.markdown(old))
        self.assertIn("up@1", items(claims.review(src, clock="archive", as_of="2026-01-05")))

    def test_evidence_revisions_and_attribution(self):
        src = sample()
        view = claims.review(src, evidence="report")
        responses = {(row["evidence"], row["author"], row["topic"]): row for row in view["responses"]}
        self.assertEqual(responses["report@1", "乙", "jobs"]["claims"], ["steady@1"])
        self.assertEqual(responses["report@1", "甲", "jobs"]["claims"], ["up@1"])
        self.assertEqual(responses["report@2", "乙", "jobs"]["unknown"], "no_response")
        self.assertEqual(responses["report@3", "甲", "jobs"]["unknown"], "no_response")
        self.assertEqual(responses["report@1", "甲", "hiring"]["unknown"], "missing_context")
        for author, gap in zip("丙丁戊", ("repost", "team", "incomplete")):
            self.assertEqual(responses["report@1", author, "jobs"]["unknown"], gap)
        rows = items(view)
        self.assertEqual(rows["back@1"]["change"]["amount"], -15)
        self.assertEqual(rows["steady@1"]["change"]["amount"], 0)
        self.assertNotIn("change", rows["later@1"])
        self.assertTrue(rows["later@1"]["basis_changed"])
        self.assertEqual(rows["report@3"]["status"], "withdrawn")
        self.assertIn("mention@1", rows)
        self.assertIn("again@1", rows)
        self.assertIn("模拟", claims.markdown(view))
        src["records"].reverse()
        src["records"].append(src["records"][0])
        self.assertEqual(view, claims.review(src, evidence="report"))

    def test_filtered_reports_keep_status_changes_without_new_targets(self):
        src = sample()
        rows = {r["id"]: r for r in src["records"] if r["version"] == 1}
        src["records"].extend([
            dict(rows["report"], id="other_report", url="https://example.org/unrelated",
                 targets=[{"author": "乙", "topic": "jobs", "direction": "unknown"}]),
            dict(rows["mention"], id="other_repost", url="https://example.org/unrelated-post",
                 ref="report@2", published="2026-01-07T12:00Z", archived="2026-01-07T13:00Z"),
        ])
        for author, topic, gap in [("丙", "jobs", "repost"), ("甲", "hiring", "missing_context")]:
            direct = ["report@1", "mention@1"] if author == "丙" else ["report@1"]
            for evidence in ("report", None):
                args = {"author": author, "topic": topic, "evidence": evidence}
                for clock, cutoff, expected in [
                    ("public", "2026-01-05", []),
                    ("public", "2026-01-06T12:30Z", ["report@2"]),
                    ("archive", "2026-01-06T12:30Z", []),
                    ("archive", "2026-01-08T12:30Z", ["report@2"]),
                    ("public", "2026-01-09", ["report@2", "report@3"]),
                    ("archive", "2026-01-09", ["report@2", "report@3"]),
                ]:
                    with self.subTest(**args, clock=clock, cutoff=cutoff):
                        view = claims.review(src, as_of=cutoff, clock=clock, **args)
                        self.assertEqual(list(items(view)), direct + expected)
                        self.assertEqual(len(view["responses"]), 1)
                        self.assertEqual(view["responses"][0]["unknown"], gap)
                        self.assertEqual(view["responses"][0]["claims"], [])
                        for key in expected:
                            self.assertEqual(items(view)[key]["targets"], [])
                        text = claims.markdown(view)
                        self.assertEqual("证据受质疑" in text, "report@2" in expected)
                        self.assertEqual("证据已撤回" in text, "report@3" in expected)

    def test_transmission_never_implies_agreement_or_leaks_a_later_repost(self):
        src = sample()
        before = claims.review(src, evidence="report", author="丙", as_of="2026-01-02")
        self.assertEqual(before["responses"][0]["unknown"], "no_response")
        after = claims.review(src, evidence="report", author="丙", as_of="2026-01-03")
        self.assertEqual(after["responses"][0]["unknown"], "repost")
        self.assertEqual(after["responses"][0]["claims"], [])
        self.assertNotIn("mention@1", items(before))
        self.assertIn("mention@1", items(after))

    def test_revised_source_is_one_response_and_late_revision_does_not_leak(self):
        src = sample()
        first = next(row for row in src["records"] if row["id"] == "up")
        src["records"].append(dict(first, version=2, published="2026-01-04T12:00Z",
                                    archived="2026-01-06T12:00Z", summary="勘误后仍为 45%。"))
        args = {"evidence": "report", "author": "甲", "topic": "jobs", "as_of": "2026-01-05"}
        past = claims.review(src, **args, clock="archive")
        self.assertEqual(past["responses"][0]["claims"], ["up@1"])
        self.assertNotIn("up@2", claims.markdown(past))
        now = claims.review(src, **args)
        self.assertEqual(now["responses"][0]["claims"], ["up@2"])
        self.assertEqual(items(now)["up@1"]["superseded_by"], "up@2")
        self.assertTrue(items(now)["up@2"]["late"])

    def test_evidence_filter_keeps_correction_but_not_obsolete_response(self):
        for replacement in (None, "new@1"):
            with self.subTest(replacement=replacement):
                rows = {r["id"]: r for r in sample()["records"] if r["version"] == 1}
                original = rows["up"]
                report = dict(rows["report"], targets=rows["report"]["targets"][:1])
                new = dict(report, id="new", url="https://example.org/new")
                unrelated = dict(original, id="aside", evidence="new@1", url="https://example.org/aside")
                repost = dict(rows["mention"], ref="new@1")
                corrected = dict(original, version=2, published="2026-01-04T12:00Z",
                                 archived="2026-01-06T12:00Z", summary="更正依据。")
                if replacement:
                    corrected["evidence"] = replacement
                else:
                    del corrected["evidence"]
                src = {"synthetic": True, "records": [
                    rows["start"], report, new, original, unrelated, repost, corrected,
                ]}
                for clock, cutoff in [("public", "2026-01-03"), ("archive", "2026-01-05")]:
                    old = claims.review(src, evidence="report", as_of=cutoff, clock=clock)
                    self.assertEqual(old["responses"][0]["claims"], ["up@1"])
                    self.assertNotIn("up@2", claims.markdown(old))
                    self.assertNotIn("new@1", items(old))
                view = claims.review(src, evidence="report")
                self.assertEqual(view["responses"][0]["claims"], [])
                self.assertEqual(view["responses"][0]["unknown"], "citation_corrected")
                self.assertEqual(items(view)["up@1"]["superseded_by"], "up@2")
                self.assertEqual(items(view)["up@2"]["summary"], "更正依据。")
                self.assertEqual(len(view["responses"]), 1)
                self.assertNotIn("aside@1", items(view))
                self.assertNotIn("mention@1", items(view))
                self.assertIn("勘误后不再引用", claims.markdown(view))
                if replacement:
                    new["archived"] = "2026-01-09T12:00Z"
                    partial = claims.review(src, evidence="report", clock="archive", as_of="2026-01-06")
                    self.assertEqual(partial["responses"][0]["claims"], [])
                    self.assertEqual(partial["responses"][0]["unknown"], "incomplete")
                    self.assertTrue(items(partial)["up@1"]["revision_incomplete"])
                    self.assertNotIn("new@1", json.dumps(partial))
                    self.assertNotIn("更正依据", claims.markdown(partial))
                    self.assertIn("勘误依据尚不全", claims.markdown(partial))
                    complete = claims.review(src, evidence="report", clock="archive", as_of="2026-01-09")
                    self.assertEqual(complete["responses"], view["responses"])
                    self.assertIn("up@2", items(complete))
                other = claims.review(src, evidence="new")
                self.assertEqual(len(other["responses"]), 1)
                self.assertEqual(set(other["responses"][0]["claims"]),
                                 {"aside@1", "up@2"} if replacement else {"aside@1"})

    def test_visible_correction_of_predecessor_keeps_original_basis(self):
        src = sample()
        start = next(r for r in src["records"] if r["id"] == "start")
        src["records"].append(dict(start, version=2, published="2026-01-04T12:00Z",
                                   archived="2026-01-06T12:00Z", value=21, summary="更正为 21%。"))
        args = {"author": "甲", "evidence": "report", "as_of": "2026-01-05"}
        old = items(claims.review(src, **args, clock="archive"))
        self.assertNotIn("start@2", old)
        self.assertNotIn("superseded_by", old["start@1"])
        now = items(claims.review(src, **args))
        self.assertEqual(now["start@1"]["superseded_by"], "start@2")
        self.assertTrue(now["start@2"]["late"])
        self.assertEqual(now["up@1"]["change"]["amount"], 25)

    def test_revised_repost_does_not_follow_unrelated_responses(self):
        src = sample()
        rows = {r["id"]: r for r in src["records"] if r["version"] == 1}
        new = dict(rows["report"], id="new", url="https://example.org/new")
        src["records"].extend([
            new, dict(rows["up"], id="aside", evidence="new@1", url="https://example.org/aside"),
            dict(rows["mention"], version=2, ref="new@1", published="2026-01-04T12:00Z",
                 archived="2026-01-06T12:00Z", summary="转发目标更正。"),
        ])
        earlier = claims.review(src, evidence="report", author="丙", clock="archive", as_of="2026-01-05")
        self.assertEqual(earlier["responses"][0]["unknown"], "repost")
        self.assertNotIn("mention@2", items(earlier))
        view = claims.review(src, evidence="report")
        self.assertEqual(items(view)["mention@1"]["superseded_by"], "mention@2")
        self.assertEqual(items(view)["mention@2"]["ref"], "new@1")
        self.assertNotIn("aside@1", items(view))
        self.assertNotIn("new@1", items(view))
        self.assertEqual(next(r for r in view["responses"] if r["author"] == "丙")["unknown"], "no_response")
        other = claims.review(src, evidence="new", author="丙")
        self.assertEqual(other["responses"][0]["unknown"], "repost")
        new["archived"] = "2026-01-09T12:00Z"
        partial = claims.review(src, evidence="report", author="丙", clock="archive", as_of="2026-01-06")
        self.assertEqual(partial["responses"][0]["unknown"], "incomplete")
        self.assertNotIn("new@1", json.dumps(partial))

    def test_invalid_sources_raise_value_error_in_either_order(self):
        for ident, change in [("start", {"author": None}), ("start", {"topic": None}),
                              ("report", {"status": []}), ("report", {"targets": None}),
                              ("report", {"targets": 1}), ("report", {"targets": [None]}),
                              ("report", {"targets": [{}]}), ("report", {"sha256": 1}),
                              ("report", {"sha256": None}), ("report", {"targets": [
                                  {"author": "甲", "topic": "jobs", "direction": "unknown", "gap": {}}]})]:
            rows = {r["id"]: r for r in sample()["records"] if r["version"] == 1}
            invalid = [rows["up"], rows["start"], rows["report"]]
            for k, v in change.items():
                if v is None and k != "sha256":
                    del rows[ident][k]
                else:
                    rows[ident][k] = v
            for records in (invalid, invalid[::-1]):
                with (
                    self.subTest(change=change, first=records[0]["id"]),
                    self.assertRaisesRegex(ValueError, f"{ident}@1"),
                ):
                    claims.validate({"synthetic": True, "records": records})

    def test_retraction_is_explicit_no_numeric_inference(self):
        src = sample()
        row = next(row for row in src["records"] if row["id"] == "back")
        row.update(action="retract", reason="作者明确撤回结论。")
        self.assertNotIn("change", items(claims.review(src))["back@1"])
        self.assertIn("撤回判断", claims.markdown(claims.review(src)))

    def test_only_same_basis_and_explicit_numbers_are_comparable(self):
        for field in ("scope", "definition", "horizon", "unit", "value"):
            src = sample()
            row = next(row for row in src["records"] if row["id"] == "back")
            if field == "value":
                row.pop("value")
                row.pop("unit")
            else:
                row[field] = "different"
            self.assertNotIn("change", items(claims.review(src))["back@1"])

    def test_invalid_sources_are_rejected(self):
        for change in [{"url": "javascript:void(0)"}, {"published": "2026-01-03"},
                       {"value": 115}, {"archived": "2025-12-31T01:00Z"},
                       {"previous": "back@1"}, {"evidence": "report@2"}, {"author": "other"}]:
            src = sample()
            row = next(row for row in src["records"] if row["id"] == "up")
            row.update(change)
            with self.assertRaises(ValueError):
                claims.review(src)

    def test_cli(self):
        with redirect_stdout(io.StringIO()) as buf:
            claims.main([str(SAMPLES / "example.json"), "--topic", "jobs", "--author", "甲",
                         "--as-of", "2026-01-06", "--format", "json"])
        view = json.loads(buf.getvalue())
        self.assertIn("report@2", items(view))
        self.assertNotIn("report@3", items(view))
        self.assertNotIn("乙", buf.getvalue())
