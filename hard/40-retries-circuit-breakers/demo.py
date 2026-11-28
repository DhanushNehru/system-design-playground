"""Retry with exponential backoff, plus a circuit breaker.

Time and sleeping are simulated so the demo is instant and predictable.
"""
from typing import Callable, List, Optional


def retry_with_backoff(call: Callable[[], str], max_tries: int = 5, base_delay: float = 0.5,
                       waits: Optional[List[float]] = None) -> str:
    """Try again after 0.5s, 1s, 2s, 4s... Real systems also add random jitter."""
    waits = waits if waits is not None else []
    for attempt in range(max_tries):
        try:
            return call()
        except ConnectionError:
            if attempt == max_tries - 1:
                raise
            waits.append(base_delay * 2 ** attempt)  # a real program would sleep here
    raise AssertionError("unreachable")


class CircuitBreaker:
    """After too many failures, stop calling for a while ("open"), then try one request."""

    def __init__(self, threshold: int, cooldown: float) -> None:
        self.threshold, self.cooldown = threshold, cooldown
        self.failures = 0
        self.opened_at: Optional[float] = None

    def call(self, fn: Callable[[], str], now: float) -> str:
        if self.opened_at is not None:
            if now - self.opened_at < self.cooldown:
                raise RuntimeError("circuit open: failing fast")
            self.opened_at = None  # half-open: let one request through
        try:
            result = fn()
            self.failures = 0
            return result
        except ConnectionError:
            self.failures += 1
            if self.failures >= self.threshold:
                self.opened_at = now
            raise


if __name__ == "__main__":
    attempts = {"n": 0}

    def flaky() -> str:
        attempts["n"] += 1
        if attempts["n"] < 4:
            raise ConnectionError("server busy")
        return "ok"

    waits: List[float] = []
    print("Retry result:", retry_with_backoff(flaky, waits=waits), "after waits", waits)

    def always_down() -> str:
        raise ConnectionError("down")

    cb = CircuitBreaker(threshold=3, cooldown=10)
    for t in range(6):
        try:
            cb.call(always_down, now=t)
        except ConnectionError:
            print(f"t={t}: call failed, really tried the server")
        except RuntimeError as e:
            print(f"t={t}: {e}")
