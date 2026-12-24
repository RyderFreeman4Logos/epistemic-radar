"""Replay annotated public sources by claim or original evidence, without network access."""

import argparse
import json
import math
import re
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from .post_markdown import literal, single_line, web_url
from .sync_corpus import TIMEZONE

ZONE = ZoneInfo(TIMEZONE)
ACTIONS = {"initial": "最早收录判断", "maintain": "维持", "revise": "修正",
           "reverse": "反向调整", "retract": "撤回判断"}
STATUS = {"published": "报告公开", "challenged": "证据受质疑", "withdrawn": "证据已撤回"}
DIRECTION = {"supports": "支持", "weakens": "削弱", "mixed": "方向混合", "unknown": "方向未知"}
GAPS = {"no_response": "未找到回应", "repost": "仅有转发", "team": "仅团队署名",
        "missing_context": "上下文缺失", "incomplete": "归档不全",
        "citation_corrected": "勘误后不再引用这份证据"}
NOTES = {"reason": "理由", "confidence": "原始置信表述", "assumptions": "假设",
         "condition": "事前改判条件", "retrospective": "事后归纳", "acknowledgment": "明确承认",
         "interests": "公开利益关系", "cost": "披露的代价", "comparison": "对照出处"}


COMMON = {"id", "version", "kind", "published", "archived", "url", "locator", "summary", "sha256"}
FIELDS = {
    "claim": {"author", "topic", "definition", "scope", "horizon", "action", "value", "unit",
              "previous", "evidence"} | NOTES.keys(),
    "evidence": {"targets", "status"},
    "reference": {"author", "ref"},
}


def instant(value):
    if len(value) < 16 or value[10] != "T" or any(c.isspace() for c in value):
        raise ValueError("请使用带时区的 ISO 时间")
    dt = datetime.fromisoformat(value)
    if not dt.tzinfo:
        raise ValueError("时间须包含时区")
    return dt


def require(row, *fields, where="记录"):
    if not isinstance(row, dict) or any(
        not isinstance(row.get(k), str) or not row[k].strip() for k in fields
    ):
        raise ValueError(f"{where} 需要非空文本字段 {fields}")


def validate(source):
    if (not isinstance(source, dict) or type(source.get("synthetic")) is not bool
            or not isinstance(source.get("records"), list)):
        raise ValueError("请提供 synthetic 标记和 records 列表")
    records = {}
    origins = {}
    for row in source["records"]:
        require(row, "id", "kind", "published", "archived", "url", "locator", "summary")
        version = row.get("version")
        if type(version) is not int or version < 1 or not re.fullmatch(r"[\w.-]+", row["id"]):
            raise ValueError("记录编号或版本无效")
        key = f"{row['id']}@{version}"
        if row["kind"] not in FIELDS or set(row) - COMMON - FIELDS[row["kind"]]:
            raise ValueError(f"{key} 包含未知字段或来源类型")
        # Check record shapes before resolving links, regardless of source order.
        optional = NOTES.keys() | {"previous", "evidence", "author", "topic", "sha256", "status"}
        require(row, *(optional & row.keys()), where=key)
        if row["kind"] == "claim":
            require(row, "author", "topic", "definition", "scope", "horizon", "action", where=key)
        elif row["kind"] == "evidence":
            if (row.get("status", "published") not in STATUS
                    or not isinstance(row.get("targets"), list) or not row["targets"]):
                raise ValueError(f"{key} 证据状态或对象无效")
            seen = set()
            for target in row["targets"]:
                require(target, "author", "topic", "direction", where=key)
                pair = (target["author"], target["topic"])
                if (set(target) - {"author", "topic", "direction", "gap"}
                        or pair in seen or target["direction"] not in DIRECTION
                        or "gap" in target and target["gap"] not in ("missing_context", "team", "incomplete")):
                    raise ValueError(f"{key} 证据对象重复或方向、缺口无效")
                seen.add(pair)
        if (not web_url(row["url"]) or instant(row["archived"]) < instant(row["published"])
                or "sha256" in row and not re.fullmatch("[a-f0-9]{64}", row["sha256"])):
            raise ValueError(f"{key} 来源或时间无效")
        if records.setdefault(key, row) != row:
            raise ValueError(f"{key} 版本冲突")
        origin = (row["url"], row["locator"], row.get("author"), row.get("topic"), version)
        if origins.setdefault(origin, key) != key:
            raise ValueError(f"{key} 来源重复，请引用原记录")

    for key, row in records.items():
        at = instant(row["published"])
        kind = row["kind"]
        if row["version"] > 1:
            old = records.get(f"{row['id']}@{row['version'] - 1}")
            if (not old or instant(old["published"]) >= at or any(
                    row.get(k) != old.get(k) for k in ("kind", "author", "topic"))):
                raise ValueError(f"{key} 版本链无效")
        if kind == "claim":
            if row["action"] not in ACTIONS:
                raise ValueError(f"{key} 判断类型无效")
            if "value" in row or "unit" in row:
                require(row, "unit")
                value = row.get("value")
                if (type(value) not in (float, int) or not math.isfinite(value)
                        or row["unit"] == "%" and not 0 <= value <= 100):
                    raise ValueError(f"{key} 数值无效")
            if row["action"] != "initial":
                require(row, "previous", "reason")
            if "previous" in row:
                prior = records.get(row["previous"])
                if (row["action"] == "initial" or not prior or prior["kind"] != "claim"
                        or instant(prior["published"]) >= at or prior["id"] == row["id"]
                        or not matches(prior, row["author"], row["topic"])):
                    raise ValueError(f"{key} 先前判断无效")
            if "evidence" in row:
                report = records.get(row["evidence"])
                if (not report or report["kind"] != "evidence" or instant(report["published"]) > at
                        or not any(matches(t, row["author"], row["topic"]) and "gap" not in t
                                   for t in report["targets"])):
                    raise ValueError(f"{key} 无对应证据或缺失上下文")
        elif kind == "reference":
            require(row, "ref", "author")
            original = records.get(row["ref"])
            if not original or original["kind"] == "reference" or instant(original["published"]) > at:
                raise ValueError(f"{key} 须引用已公开的原始判断或证据")
    return records


def matches(row, author, topic):
    return (not author or row["author"] == author) and (not topic or row["topic"] == topic)


def history(available, direct, author):
    """Include visible corrections and their cited predecessors, never unrelated responses."""
    pending = list(direct)
    editions = defaultdict(list)
    reports = set()
    for key, row in available.items():
        if row["kind"] == "evidence":
            # Later status changes still apply even without matching targets.
            if key in direct:
                reports.add(row["id"])
            elif row["id"] in reports:
                pending.append(key)
        else:
            editions[row["id"]].append(key)
            if row.get("ref") in direct and (not author or row["author"] == author):
                pending.append(key)

    # Editions can point to different, older records. Visit each visible key once.
    selected = set()
    while pending:
        key = pending.pop()
        if key in selected:
            continue
        selected.add(key)
        row = available[key]
        pending.extend(editions.pop(row["id"], ()))
        pending.extend(row[f] for f in ("previous", "evidence") if f in row)
    return [row for k, row in available.items() if k in selected]


def review(source, *, author=None, topic=None, evidence=None, as_of=None, clock="public"):
    records = validate(source)
    if clock not in ("public", "archive"):
        raise ValueError("无效时钟")
    day = date.fromisoformat(as_of) if as_of and len(as_of) == 10 else None
    end = instant(as_of) if as_of and not day else None

    def visible(value):
        if day:
            return instant(value).astimezone(ZONE).date() <= day
        return end is None or instant(value) <= end

    # Resolve only visible sources. A late report cannot supply a past archive response.
    ordered = sorted(records, key=lambda k: (instant(records[k]["published"]),
                     {"evidence": 0, "claim": 1, "reference": 2}[records[k]["kind"]], k))
    available = {}
    incomplete_versions = {}
    selected = set()
    responses = []
    for key in ordered:
        row = records[key]
        late = not visible(row["archived"])
        if not visible(row["published"]) or clock == "archive" and late:
            continue
        if any(row[f] not in available for f in ("evidence", "previous", "ref") if f in row):
            # An archived correction still invalidates the old edition even if its
            # sources have not arrived. Keep its version only, never the missing link.
            if row["version"] > 1:
                incomplete_versions[row["id"]] = row["version"]
            continue
        entry = dict(row, key=key, late=late)
        available[key] = entry
        if row["kind"] == "evidence":
            entry["targets"] = [t for t in row["targets"] if matches(t, author, topic)]
            if entry["targets"] and (not evidence or row["id"] == evidence):
                selected.add(key)
        elif row["kind"] == "claim" and matches(row, author, topic):
            if not evidence or row.get("evidence") in selected:
                selected.add(key)
            if "previous" in row:
                old = available[row["previous"]]
                if any(old[k] != row[k] for k in ("definition", "scope", "horizon")):
                    entry["basis_changed"] = True
                elif "value" in old and "value" in row:
                    if old["unit"] != row["unit"]:
                        entry["basis_changed"] = True
                    elif "retract" not in (old["action"], row["action"]):
                        entry["change"] = {"amount": row["value"] - old["value"],
                                           "unit": "pp" if row["unit"] == "%" else row["unit"]}

    items = history(available, selected, author)
    # A corrected edition remains inspectable but isn't a second independent response.
    updates = defaultdict(list)
    references = set()
    incomplete_references = set()
    latest = {}
    for row in items:
        if row["kind"] != "evidence":
            if row["id"] in latest:
                latest[row["id"]]["superseded_by"] = row["key"]
            latest[row["id"]] = row
    corrected = {(row["evidence"], row["author"], row["topic"]) for row in items
                 if "evidence" in row and "superseded_by" in row}
    incomplete = set()
    for row in latest.values():
        if row["version"] < incomplete_versions.get(row["id"], 0):
            row["revision_incomplete"] = True
            if "evidence" in row:
                incomplete.add((row["evidence"], row["author"], row["topic"]))
            elif "ref" in row:
                incomplete_references.add((row["ref"], row["author"]))
        elif "ref" in row:
            references.add((row["ref"], row["author"]))
        elif "evidence" in row:
            updates[row["evidence"], row["author"], row["topic"]].append(row["key"])
    for row in items:
        if row["kind"] == "evidence" and (not evidence or row["id"] == evidence):
            for target in row["targets"]:
                binding = (row["key"], target["author"], target["topic"])
                group = updates[binding]
                response = dict(target, evidence=row["key"], claims=group)
                if not group and binding in incomplete:
                    response["unknown"] = "incomplete"
                elif not group and binding in corrected:
                    response["unknown"] = "citation_corrected"
                elif not group:
                    ref = (row["key"], target["author"])
                    gap = "incomplete" if ref in incomplete_references else "no_response"
                    response["unknown"] = target.get("gap", "repost" if ref in references else gap)
                responses.append(response)
    return {"synthetic": source["synthetic"], "clock": clock, "as_of": as_of,
            "items": items, "responses": responses}


def markdown(view):
    label = "模拟数据" if view["synthetic"] else "公开来源"
    clock = "公开" if view["clock"] == "public" else "已入库"
    lines = [f"# 命题时间线 · {label} · {clock} · {view['as_of'] or '全部时间'}", ""]
    if not view["items"]:
        lines.append("未知，所选范围内没有可用记录。")
    for row in view["items"]:
        src = f"公开 {row['published']} · 入库 {row['archived']}"
        if row["late"]:
            src += "（截止后补录）"
        lines.extend([f"## {single_line(row['key'])} · {src}", "",
                      f"{single_line(row['summary'])} [{single_line(row['locator'])}](<{literal(row['url'])}>)"])
        if row.get("revision_incomplete"):
            lines.append("- 已有勘误，勘误依据尚不全。旧版不计入当前结果。")
        if "superseded_by" in row:
            lines.append(f"- 修订见 {row['superseded_by']}，旧版不计入当前结果。")
        if row["kind"] == "claim":
            lines.append(single_line(f"- {row['author']} · {row['topic']} · {ACTIONS[row['action']]}"))
            lines.append(single_line(f"- {row['definition']} · {row['scope']} · {row['horizon']}"))
            for field, title in NOTES.items():
                if field in row:
                    lines.append(f"- {title} · {single_line(row[field])}")
            if "value" in row:
                lines.append(f"- 数值 {row['value']} {single_line(row['unit'])}")
            if "previous" in row:
                lines.append(f"- 前次判断 {row['previous']}")
            if "evidence" in row:
                lines.append(f"- 依据 {row['evidence']}")
            if "change" in row:
                diff = row["change"]
                unit = "个百分点" if diff["unit"] == "pp" else single_line(diff["unit"])
                lines.append(f"- 变化 {diff['amount']:+g} {unit}")
            elif row.get("basis_changed"):
                lines.append("- 比较口径已变，未计算差值。")
        elif row["kind"] == "reference":
            lines.append(f"- {single_line(row['author'])} 转述 {row['ref']}，不计为新判断。")
        else:
            lines.append("- " + STATUS[row.get("status", "published")])
            for response in view["responses"]:
                if response["evidence"] == row["key"]:
                    label = f"{response['author']} · {response['topic']} · {DIRECTION[response['direction']]}"
                    result = "、".join(response["claims"]) or "未知，" + GAPS[response["unknown"]]
                    lines.append(f"- {single_line(label)} → {result}")
        lines.append("")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--author")
    parser.add_argument("--topic")
    parser.add_argument("--evidence")
    parser.add_argument("--as-of", help="洛杉矶日期或带时区的 ISO 时间")
    parser.add_argument("--clock", choices=("public", "archive"), default="public")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    args = parser.parse_args(argv)
    try:
        view = review(json.loads(args.source.read_bytes()), author=args.author, topic=args.topic,
                      evidence=args.evidence, as_of=args.as_of, clock=args.clock)
    except (OSError, ValueError, TypeError, KeyError, OverflowError) as exc:
        parser.error(str(exc))
    print(markdown(view) if args.format == "markdown" else json.dumps(view, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
