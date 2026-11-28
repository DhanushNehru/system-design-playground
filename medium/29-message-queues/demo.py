"""An in-memory message queue with a worker.

The producer drops jobs in the queue and moves on. A worker handles them later.
"""
from collections import deque
from typing import Callable, Deque, List


class Queue:
    def __init__(self) -> None:
        self._jobs: Deque[str] = deque()

    def send(self, message: str) -> None:
        self._jobs.append(message)

    def receive(self) -> str:
        return self._jobs.popleft()

    def __len__(self) -> int:
        return len(self._jobs)


def run_worker(queue: Queue, handle: Callable[[str], None], max_jobs: int = 100) -> int:
    """Process jobs until the queue is empty. Returns how many were handled."""
    done = 0
    while len(queue) and done < max_jobs:
        handle(queue.receive())
        done += 1
    return done


if __name__ == "__main__":
    queue = Queue()
    log: List[str] = []

    # The web request only enqueues the work, so the user gets a fast reply.
    for order in ["order-1", "order-2", "order-3"]:
        queue.send(order)
        print(f"Web server: accepted {order}, replied 'we got it' right away")
    print(f"Queue length: {len(queue)}")

    # Later, a worker sends the confirmation emails at its own pace.
    run_worker(queue, lambda m: log.append(f"emailed receipt for {m}"))
    print("Worker log:", log)
    print(f"Queue length: {len(queue)}")
