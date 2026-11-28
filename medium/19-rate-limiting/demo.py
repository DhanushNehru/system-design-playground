"""Two rate limiters: token bucket and sliding window.

Time is passed in as a number so results are predictable.
"""
from collections import deque
from typing import Deque


class TokenBucket:
    """Holds up to `capacity` tokens and refills `rate` per second. Each request costs tokens.
    Allows short bursts, then settles to the refill rate."""

    def __init__(self, capacity: float, rate: float) -> None:
        self.capacity, self.rate = capacity, rate
        self.tokens = capacity
        self.last = 0.0

    def allow(self, now: float, cost: float = 1.0) -> bool:
        self.tokens = min(self.capacity, self.tokens + (now - self.last) * self.rate)
        self.last = now
        if self.tokens >= cost:
            self.tokens -= cost
            return True
        return False


class SlidingWindow:
    """Allows at most `limit` requests in any window of `window` seconds."""

    def __init__(self, limit: int, window: float) -> None:
        self.limit, self.window = limit, window
        self.hits: Deque[float] = deque()

    def allow(self, now: float) -> bool:
        while self.hits and now - self.hits[0] >= self.window:
            self.hits.popleft()
        if len(self.hits) < self.limit:
            self.hits.append(now)
            return True
        return False


if __name__ == "__main__":
    bucket = TokenBucket(capacity=3, rate=1)
    print("Token bucket (3 tokens, +1 per second), 5 requests at t=0:",
          [bucket.allow(0) for _ in range(5)])
    print("One second later:", bucket.allow(1))

    window = SlidingWindow(limit=2, window=10)
    print("Sliding window (2 per 10s), requests at t=0,1,2,11:",
          [window.allow(t) for t in (0, 1, 2, 11)])

    # AI-era twist: charge by tokens, not by request.
    llm = TokenBucket(capacity=1000, rate=100)
    print("LLM budget: a 900-token prompt ->", llm.allow(0, cost=900),
          "| another 900 right away ->", llm.allow(0, cost=900))
