"""An LRU cache with optional time-to-live (TTL).

LRU = least recently used: when the cache is full, drop the item nobody has touched for longest.
TTL = time to live: an item expires after a set time, even if there is space.
Time is passed in as a number so the demo and tests are predictable.
"""
from collections import OrderedDict
from typing import Callable, Optional, Tuple


class LRUCache:
    def __init__(self, capacity: int, ttl: Optional[float] = None,
                 clock: Callable[[], float] = lambda: 0.0) -> None:
        self.capacity = capacity
        self.ttl = ttl
        self.clock = clock
        self._items: "OrderedDict[str, Tuple[str, float]]" = OrderedDict()

    def get(self, key: str) -> Optional[str]:
        entry = self._items.get(key)
        if entry is None:
            return None
        value, stored_at = entry
        if self.ttl is not None and self.clock() - stored_at >= self.ttl:
            del self._items[key]  # expired
            return None
        self._items.move_to_end(key)  # mark as most recently used
        return value

    def put(self, key: str, value: str) -> None:
        self._items[key] = (value, self.clock())
        self._items.move_to_end(key)
        if len(self._items) > self.capacity:
            self._items.popitem(last=False)  # drop the least recently used


if __name__ == "__main__":
    now = [0.0]
    cache = LRUCache(capacity=2, ttl=10, clock=lambda: now[0])
    cache.put("a", "1")
    cache.put("b", "2")
    cache.get("a")  # touching "a" makes "b" the least recently used
    cache.put("c", "3")  # cache is full, so "b" is evicted
    print("After adding c:", {k: cache.get(k) for k in "abc"})
    now[0] = 11  # 11 seconds pass
    print("11 seconds later (TTL is 10):", {k: cache.get(k) for k in "abc"})
