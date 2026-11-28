"""Consistent hashing: add a node and only a few keys move."""
import hashlib
from bisect import bisect
from typing import Dict, List, Tuple


def h(value: str) -> int:
    return int.from_bytes(hashlib.sha256(value.encode()).digest()[:8], "big")


class Ring:
    """Nodes sit on a circle. A key belongs to the first node clockwise from it.
    Each node gets many "virtual nodes" so the load spreads evenly."""

    def __init__(self, nodes: List[str], vnodes: int = 100) -> None:
        self.vnodes = vnodes
        self._ring: List[Tuple[int, str]] = []
        for n in nodes:
            self.add(n)

    def add(self, node: str) -> None:
        for i in range(self.vnodes):
            self._ring.append((h(f"{node}#{i}"), node))
        self._ring.sort()

    def node_for(self, key: str) -> str:
        points = [p for p, _ in self._ring]
        i = bisect(points, h(key)) % len(self._ring)
        return self._ring[i][1]


if __name__ == "__main__":
    keys = [f"user{i}" for i in range(10_000)]
    ring = Ring(["A", "B", "C", "D"])
    before: Dict[str, str] = {k: ring.node_for(k) for k in keys}
    ring.add("E")
    moved = sum(1 for k in keys if ring.node_for(k) != before[k])
    print(f"Consistent hashing: adding a 5th node moved {moved} of {len(keys)} keys "
          f"({moved / len(keys):.0%}). The ideal is about 20%.")

    mod_moved = sum(1 for k in keys if h(k) % 4 != h(k) % 5)
    print(f"hash % N          : the same change moves {mod_moved} keys ({mod_moved / len(keys):.0%}).")
