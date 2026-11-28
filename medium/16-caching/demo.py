"""Why caching helps: a slow database with and without a cache in front.

The "database" pretends each read takes 50 ms. Time is simulated, so this runs instantly.
"""
from typing import Dict, List

DB_COST_MS = 50
CACHE_COST_MS = 1


def serve(requests: List[str], use_cache: bool) -> int:
    """Return the total simulated time in ms to answer all requests."""
    cache: Dict[str, str] = {}
    total = 0
    for key in requests:
        if use_cache and key in cache:
            total += CACHE_COST_MS
        else:
            total += DB_COST_MS
            if use_cache:
                cache[key] = f"value-of-{key}"
    return total


if __name__ == "__main__":
    # Popular items get asked for again and again.
    traffic = ["home", "news", "home", "home", "shop", "news", "home", "home", "news", "home"]
    before = serve(traffic, use_cache=False)
    after = serve(traffic, use_cache=True)
    print(f"Without cache: {before} ms")
    print(f"With cache   : {after} ms")
    print(f"Speed-up     : {before / after:.1f}x")
