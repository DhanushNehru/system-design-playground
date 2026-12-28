"""Retry with exponential backoff (with optional jitter), plus a circuit breaker.

Time and sleeping are simulated so the demo is instant and predictable.
"""
import random
from typing import Callable, List, Optional


def retry_with_backoff(call: Callable[[], str], max_tries: int = 5, base_delay: float = 0.5,
                       waits: Optional[List[float]] = None, jitter: bool = False,
                       rng: Optional[random.Random] = None) -> str:
    """Try again after 0.5s, 1s, 2s, 4s...

    With jitter=True ("full jitter"), each wait is a random amount between 0 and
    that delay, so many clients that failed together do not all retry together.
    Pass a seeded random.Random as rng to make the waits repeatable.
    """
    waits = waits if waits is not None else []
    rng = rng if rng is not None else random.Random()
    for attempt in range(max_tries):
        try:
            return call()
        except ConnectionError:
            if attempt == max_tries - 1:
                raise
            delay = base_delay * 2 ** attempt
            if jitter:
                delay = rng.uniform(0, delay)
            waits.append(delay)  # a real program would sleep here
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


def make_flaky(failures: int) -> Callable[[], str]:
    """A fake server call that fails a few times, then works."""
    attempts = {"n": 0}

    def flaky() -> str:
        attempts["n"] += 1
        if attempts["n"] <= failures:
            raise ConnectionError("server busy")
        return "ok"

    return flaky


if __name__ == "__main__":
    waits: List[float] = []
    print("Retry result:", retry_with_backoff(make_flaky(3), waits=waits), "after waits", waits)

    # Before: three clients fail at the same moment and retry at the same moments.
    # After: with jitter, their waits are spread out, so the server is not hit all at once.
    rng = random.Random(42)  # seeded so the output is the same every run
    for label, use_jitter in (("Without jitter", False), ("With full jitter", True)):
        print(label + ":")
        for client in range(1, 4):
            waits = []
            retry_with_backoff(make_flaky(3), waits=waits, jitter=use_jitter, rng=rng)
            print(f"  client {client} waits", [round(w, 2) for w in waits])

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
