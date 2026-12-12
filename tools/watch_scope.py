"""Parse an approved watch list with optional per-account start dates."""
from datetime import date


def watch_starts(path, default):
    starts = {}
    for line in path.read_text().splitlines():
        fields = line.split()
        if len(fields) not in (1, 2):
            raise ValueError("each watch line needs a key and optional ISO date")
        start = date.fromisoformat(fields[1]) if len(fields) == 2 else default
        starts[fields[0]] = min(start, starts.get(fields[0], start))
    return starts
