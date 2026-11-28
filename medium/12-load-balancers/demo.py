"""A tiny load balancer with health checks.

Requests go to healthy servers in turn. When a server dies, traffic skips it.
"""
from itertools import count
from typing import Dict, List


class Server:
    def __init__(self, name: str) -> None:
        self.name = name
        self.healthy = True
        self.served = 0

    def handle(self, request_id: int) -> str:
        self.served += 1
        return f"{self.name} handled request {request_id}"


class LoadBalancer:
    def __init__(self, servers: List[Server]) -> None:
        self.servers = servers
        self._turn = count()

    def route(self, request_id: int) -> str:
        healthy = [s for s in self.servers if s.healthy]
        if not healthy:
            raise RuntimeError("no healthy servers: the site is down")
        server = healthy[next(self._turn) % len(healthy)]
        return server.handle(request_id)


def tally(servers: List[Server]) -> Dict[str, int]:
    return {s.name: s.served for s in servers}


if __name__ == "__main__":
    servers = [Server("A"), Server("B"), Server("C")]
    lb = LoadBalancer(servers)
    print("Before: all three servers healthy")
    for i in range(6):
        print(" ", lb.route(i))
    servers[1].healthy = False
    print("Server B crashes. The balancer stops sending it traffic:")
    for i in range(6, 12):
        print(" ", lb.route(i))
    print("Totals:", tally(servers))
