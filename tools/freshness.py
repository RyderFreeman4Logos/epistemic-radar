"""Public timeline freshness. Never publish private watch keys or a silent roster."""
import hashlib
import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

STALE_SECONDS = 6 * 3600


def snapshot(days, heads, starts, today, entries):
    current = today.isoformat()
    reports = {}
    visible = set()
    latest = {}
    for entry in entries:
        day = entry["date"]
        expected = sum(start.isoformat() <= day for start in starts.values())
        reports[day] = {
            "basis": "in_day" if day == current else "post_close",
            "expected": expected, **entry["coverage"],
            "live_heads": 0, "postclose_heads": 0, "authors": {},
            "latest_post": None, "last_head": None,
        }
        for post in days[day].values():
            actor = post["author"].get("id")
            if actor:
                visible.add(actor)
                stamp = int(datetime.fromisoformat(post["posted_at"]).timestamp())
                latest[day, actor] = max(stamp, latest.get((day, actor), 0))
                reports[day]["latest_post"] = max(stamp, reports[day]["latest_post"] or 0)

    # A dated reply can arrive on a peer's page before its author's own
    # window exists. Keep the publication time, without claiming a check.
    for (day, actor), stamp in latest.items():
        reports[day]["authors"][actor] = {
            "last_head": None, "qualifying_head": None, "latest_post": stamp, "complete": None,
        }
    for day, actor, live, closed, qualifying, complete in heads:
        if day not in reports:
            continue
        info = reports[day]
        info["live_heads"] += int(live is not None)
        info["postclose_heads"] += int(closed is not None)
        last = closed if closed is not None else live
        if last is not None:
            info["last_head"] = max(last, info["last_head"] or 0)
        if actor in visible:
            previous = info["authors"].get(actor, {})
            info["authors"][actor] = {
                "last_head": max(previous.get("last_head") or 0, last or 0) or None,
                "qualifying_head": max(previous.get("qualifying_head") or 0, qualifying or 0) or None,
                "latest_post": latest.get((day, actor)),
                "complete": complete and previous.get("complete") is not False,
            }

    last = max((v["last_head"] for v in reports.values() if v["last_head"] is not None), default=None)
    return {
        "schema": "radar-freshness-v1", "as_of_day": current,
        "last_head_utc": datetime.fromtimestamp(last, timezone.utc).isoformat() if last else None,
        "days": reports,
    }


def age(now, stamp, limit):
    if type(stamp) is not int or not 0 < stamp <= now:
        return {"state": "unknown"}
    elapsed = now - stamp
    return {"state": "stale" if elapsed > limit else "recent", "age_seconds": elapsed,
            "utc": datetime.fromtimestamp(stamp, timezone.utc).isoformat()}


def report(data, day, actor, now, receipt):
    info = data["days"].get(day, {})
    row = info.get("authors", {}).get(actor, {}) if actor else info
    known = bool(info.get("expected")) and info.get("windows") == info["expected"]
    if actor and row.get("complete") is None:
        known = False
    result = {
        "scope": "registered" if known else "unknown",
        "date": day, "basis_at_export": info.get("basis", "unknown"),
        "windows": info.get("windows"), "expected": info.get("expected"),
        "verified_heads": info.get("verified_heads"), "complete_windows": info.get("complete_windows"),
        "last_head": age(now, row.get("last_head"), STALE_SECONDS),
        "latest_post": age(now, row.get("latest_post"), STALE_SECONDS),
        "export": age(now, receipt.get("export"), 3600),
        "push": age(now, receipt.get("push"), 3600),
        "remote_check": age(now, receipt.get("verified"), 3600),
    }
    if actor:
        result.update(author_id=actor, complete=row.get("complete"),
                      qualifying_head=row.get("qualifying_head"))
    return result


def read_snapshot(directory, catalog):
    """The freshness and post files must belong to the same export."""
    ref = catalog.get("freshness")
    if ref is None:  # Earlier compact exports did not include account clocks.
        return {"days": {}}
    data = (directory / "freshness.json").read_bytes()
    if ref["path"] != "freshness.json" or hashlib.sha256(data).hexdigest() != ref["sha256"]:
        raise ValueError("freshness data does not match this catalog")
    result = json.loads(data)
    if result["schema"] != "radar-freshness-v1":
        raise ValueError("unknown freshness schema")
    return result


def latest_by_author(data, actors, now):
    """Keep the two clocks independent across LA midnight, including quiet days."""
    clocks = {actor: {"last_head": 0, "latest_post": 0} for actor in actors}
    for day in data["days"].values():
        for actor, row in day.get("authors", {}).items():
            if actor in clocks:
                for field, previous in clocks[actor].items():
                    stamp = row.get(field)
                    if type(stamp) is int and stamp > previous:
                        clocks[actor][field] = stamp
    return {actor: {field: age(now, stamp, STALE_SECONDS) for field, stamp in values.items()}
            for actor, values in clocks.items()}


def revision(catalog, directory=Path("posts")):
    """Resolve the posts revision, even when main has advanced in another directory."""
    try:
        sha = subprocess.check_output(["git", "log", "-1", "--format=%H", "--", ":/posts"],
                                      cwd=directory, text=True, stderr=subprocess.DEVNULL).strip()
        if re.fullmatch("[0-9a-f]{40}", sha):
            pinned = subprocess.check_output(["git", "show", f"{sha}:posts/catalog.json"],
                                             cwd=directory, stderr=subprocess.DEVNULL)
            if pinned == catalog:
                return sha
    except (OSError, subprocess.SubprocessError):
        pass
    return None


def heartbeat(catalog):
    """Read only the status on this checkout's pinned posts revision."""
    from urllib.request import urlopen

    sha = revision(catalog)
    if not sha:
        return {}
    try:
        url = f"https://api.github.com/repos/RyderFreeman4Logos/epistemic-radar/commits/{sha}/status"
        with urlopen(url, timeout=10) as response:
            status = json.load(response)
        if status["sha"] != sha:
            return {}
        for item in status["statuses"]:
            if item["context"] == "radar/publication" and item["state"] == "success":
                match = re.fullmatch(r"export=([0-9]+) push=([0-9]+|unknown) verified=([0-9]+)",
                                     item["description"])
                if match:
                    return {key: int(n) for key, n in zip(("export", "push", "verified"), match.groups())
                            if n.isdigit()}
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError):
        pass
    return {}


if __name__ == "__main__":
    import argparse
    from zoneinfo import ZoneInfo

    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--date", help="Los Angeles date, defaults to today")
    cli.add_argument("--account", help="numeric X author ID")
    cli.add_argument("--online", action="store_true", help="check GitHub for the publication receipt")
    args = cli.parse_args()
    now = datetime.now(ZoneInfo("America/Los_Angeles"))
    directory = Path("posts")
    try:
        catalog = (directory / "catalog.json").read_bytes()
        data = read_snapshot(directory, json.loads(catalog))
    except (OSError, KeyError, TypeError, ValueError) as error:
        cli.error(str(error))
    print(json.dumps(report(data, args.date or now.date().isoformat(), args.account,
                            int(now.timestamp()), heartbeat(catalog) if args.online else {}), indent=2))
