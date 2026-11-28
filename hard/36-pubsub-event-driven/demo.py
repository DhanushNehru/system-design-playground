"""A minimal pub/sub broker.

Publishers send to a topic. Every subscriber of that topic gets a copy.
Publishers and subscribers never need to know about each other.
"""
from collections import defaultdict
from typing import Callable, DefaultDict, List


class Broker:
    def __init__(self) -> None:
        self._subs: DefaultDict[str, List[Callable[[str], None]]] = defaultdict(list)

    def subscribe(self, topic: str, handler: Callable[[str], None]) -> None:
        self._subs[topic].append(handler)

    def publish(self, topic: str, message: str) -> int:
        """Deliver to every subscriber. Returns how many received it."""
        for handler in self._subs[topic]:
            handler(message)
        return len(self._subs[topic])


if __name__ == "__main__":
    broker = Broker()
    broker.subscribe("order.placed", lambda m: print("  Email service  :", f"send receipt for {m}"))
    broker.subscribe("order.placed", lambda m: print("  Inventory      :", f"reserve stock for {m}"))
    broker.subscribe("order.placed", lambda m: print("  Analytics      :", f"count {m}"))
    broker.subscribe("user.signup", lambda m: print("  Welcome service:", m))

    print("Publish one 'order.placed' event:")
    n = broker.publish("order.placed", "order-42")
    print(f"{n} services reacted. The order service knows none of them.")
