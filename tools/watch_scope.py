"""Parse an approved watch list with optional per-account start dates."""
import json
from datetime import date, timedelta

LOOKBACK = timedelta(days=21)


def watch_starts(path, default):
    starts = {}
    for line in path.read_text().splitlines():
        fields = line.split()
        if len(fields) not in (1, 2):
            raise ValueError("each watch line needs a key and optional ISO date")
        start = date.fromisoformat(fields[1]) if len(fields) == 2 else default
        starts[fields[0]] = min(start, starts.get(fields[0], start))
    return starts


def approved_starts(path, extra_default=None):
    """Use the same enrollment floor for publication and historical retries."""
    from .sync_corpus import START

    starts = watch_starts(path, START)
    extra = path.with_name("radar-extra-watch-keys.txt")
    if extra.is_file():
        for key, start in watch_starts(extra, extra_default or START).items():
            starts[key] = min(start, starts.get(key, start))
    ledger = path.with_name("radar-watch-joins.json")
    if ledger.is_file():
        for key, joined in json.loads(ledger.read_bytes()).items():
            if key in starts and joined:
                starts[key] = min(starts[key], date.fromisoformat(joined) - LOOKBACK)
    return starts


if __name__ == "__main__":
    import sys
    from pathlib import Path

    for key, start in approved_starts(Path(sys.argv[1])).items():
        print(key, start)
