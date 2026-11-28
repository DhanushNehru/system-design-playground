"""Simple leader election with heartbeats.

Rule: the live node with the lowest id leads. Nodes that stop sending heartbeats
for `timeout` ticks are treated as dead. This is a teaching toy, not real consensus:
real systems (Raft, Paxos) also handle network splits safely.
"""
from typing import Dict, Optional


class Cluster:
    def __init__(self, node_ids, timeout: int = 3) -> None:
        self.timeout = timeout
        self.now = 0
        self.last_beat: Dict[int, int] = {n: 0 for n in node_ids}

    def heartbeat(self, node: int) -> None:
        self.last_beat[node] = self.now

    def tick(self) -> None:
        self.now += 1

    def alive(self):
        return [n for n, t in self.last_beat.items() if self.now - t <= self.timeout]

    def leader(self) -> Optional[int]:
        live = self.alive()
        return min(live) if live else None


if __name__ == "__main__":
    c = Cluster([1, 2, 3])
    for t in range(8):
        c.tick()
        for node in (1, 2, 3):
            if not (node == 1 and t >= 3):  # node 1 stops sending heartbeats at t=3
                c.heartbeat(node)
        print(f"t={c.now}: alive={c.alive()} leader={c.leader()}")
