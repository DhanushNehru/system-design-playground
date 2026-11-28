"""Load balancing algorithms side by side: round robin, least connections, hashing."""
import hashlib
from typing import Dict, List


class Pool:
    def __init__(self, names: List[str]) -> None:
        self.names = names
        self.active: Dict[str, int] = {n: 0 for n in names}  # open connections per server
        self._next = 0

    def round_robin(self) -> str:
        """Take servers in order. Simple, and fair when requests cost about the same."""
        name = self.names[self._next % len(self.names)]
        self._next += 1
        return name

    def least_connections(self) -> str:
        """Pick the server with the fewest open connections. Good when requests vary a lot."""
        return min(self.names, key=lambda n: self.active[n])

    def hash_key(self, key: str) -> str:
        """The same key always lands on the same server (useful for sticky sessions)."""
        digest = hashlib.sha256(key.encode()).digest()
        return self.names[int.from_bytes(digest[:8], "big") % len(self.names)]


if __name__ == "__main__":
    pool = Pool(["A", "B", "C"])
    print("Round robin     :", [pool.round_robin() for _ in range(6)])

    # Server A is stuck with 5 slow requests. B and C are nearly idle.
    pool.active.update({"A": 5, "B": 1, "C": 0})
    print("Least connection:", pool.least_connections(), "(A is busy, so it is avoided)")

    users = ["ana", "ben", "cy", "dee"]
    print("Hash by user    :", {u: pool.hash_key(u) for u in users})
    print("Same again      :", {u: pool.hash_key(u) for u in users})
