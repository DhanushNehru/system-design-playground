"""Eventual consistency: a leader and a follower that catches up later.

Writes go to the leader. The follower gets them after a delay (replication lag),
so a read from the follower can be stale for a short while.
"""
from typing import Dict, List, Tuple


class Replica:
    def __init__(self, name: str) -> None:
        self.name = name
        self.data: Dict[str, str] = {}


class Cluster:
    def __init__(self, lag: int) -> None:
        self.leader, self.follower = Replica("leader"), Replica("follower")
        self.lag = lag  # ticks before a write reaches the follower
        self.now = 0
        self._pending: List[Tuple[int, str, str]] = []

    def write(self, key: str, value: str) -> None:
        self.leader.data[key] = value
        self._pending.append((self.now + self.lag, key, value))

    def tick(self) -> None:
        self.now += 1
        due = [p for p in self._pending if p[0] <= self.now]
        for _, k, v in due:
            self.follower.data[k] = v
        self._pending = [p for p in self._pending if p[0] > self.now]


if __name__ == "__main__":
    c = Cluster(lag=3)
    c.write("profile", "new photo")
    for t in range(5):
        print(f"t={c.now}: leader={c.leader.data.get('profile')!r:12} "
              f"follower={c.follower.data.get('profile')!r}")
        c.tick()
    print("After enough time every replica agrees: that is eventual consistency.")
