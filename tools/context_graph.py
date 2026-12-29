"""Follow public status IDs from the approved roots, never conversation IDs."""

from collections import deque

if __package__:
    from .sync_corpus import POST
else:
    from sync_corpus import POST

DEFAULT_DEPTH = 20
MAX_DEPTH = 64


def validate_depth(depth):
    if type(depth) is not int or not 0 <= depth <= MAX_DEPTH:
        raise ValueError(f"context depth must be between 0 and {MAX_DEPTH}")
    return depth


def has_body(post):
    return bool(post and any(post.get(k) for k in ("text", "article", "media")))


def targets(post):
    for kind in ("reply_to", "quotes"):
        url = post.get(kind)
        match = POST.fullmatch(url) if isinstance(url, str) else None
        if match:
            yield kind, match[1]


def walk(posts, roots, depth=DEFAULT_DEPTH, *, resolve=None, blocked=()):
    """Return shortest distances and all edges, preserving cycles and shared links.

    The optional resolver may hydrate posts in place. Call it once per reachable
    ID, including preview-only nodes. A root is at distance zero.
    """
    validate_depth(depth)
    roots = set(roots)
    queue = deque((key, 0) for key in sorted(roots, reverse=True))
    seen = set()
    distances = {}
    edges = []
    while queue:
        key, level = queue.popleft()
        if key in seen or key in blocked:
            continue
        seen.add(key)
        if resolve is not None:
            resolve(key, level)
        if key in blocked or key not in posts:
            continue
        # An explicit reply/quote can lead to an available ancestor past a missing body.
        if not has_body(posts[key]) and key not in roots and not any(targets(posts[key])):
            continue
        distances[key] = level
        for kind, target in targets(posts[key]):
            status = "limit" if level == depth else "missing"
            edges.append(
                {"source": key, "target": target, "kind": kind, "status": status}
            )
            if level < depth and target not in seen:
                queue.append((target, level + 1))
    for edge in edges:
        if edge["target"] in distances and has_body(posts[edge["target"]]):
            edge["status"] = "available"
    return distances, edges
