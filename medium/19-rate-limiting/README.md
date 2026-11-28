# 19. Rate limiting

*Level: Medium*

## 1. One-line definition

Rate limiting caps how many requests someone can make in a period of time.

## 2. Everyday analogy

A bouncer letting people in a few at a time so the club does not get overcrowded.

## 3. Diagram

```mermaid
flowchart LR
    R[Request] --> L{Under the limit?}
    L -- Yes --> A[Handle it]
    L -- No --> B["Reject: HTTP 429 Too Many Requests"]
```

## 4. How it works

1. Decide who is limited: per user, per API key, per IP address, or for everyone.
2. Token bucket: a bucket refills at a steady rate, each request uses a token, and short bursts are allowed.
3. Sliding window: allow at most N requests in any window of time.
4. When a client goes over the limit, reply with HTTP 429 and often a Retry-After header.
5. In several servers, keep the counters in a shared store, so the limit holds across them.
6. The demo shows both a token bucket and a sliding window.

## 5. Trade-offs

**Use it when:**

- Public APIs, login pages, expensive endpoints.
- To stop abuse and keep things fair.

**Be careful when:**

- Limits that are too strict frustrate real users.
- Per-IP limits can punish many users behind one shared address.

## 6. Real-world example

A login page allows only a few wrong passwords per minute, which slows down guessing attacks.

## 7. AI-era note

AI APIs often limit by tokens (the size of text), not just requests, because a long prompt costs far more than a short one.

## 8. Common interview questions

**Q: What does HTTP 429 mean?**

A: Too many requests. The client should slow down and retry later.

**Q: How is a token bucket different from a sliding window?**

A: A token bucket allows bursts up to its size, then a steady rate. A sliding window counts requests in a moving time span.

**Q: Why rate limit by tokens for LLMs?**

A: Cost and load depend on text size, so counting requests alone is unfair and unsafe.

## Try the demo

From this folder (Python 3.10 or newer, standard library only):

```bash
python demo.py          # prints a clear before/after
python -m unittest test_demo   # run the tests
```

## 9. Links

- [Previous: 18. Cache eviction and TTL](../../medium/18-cache-eviction-ttl/README.md)
- [Next: 20. API gateway](../../medium/20-api-gateway/README.md)
- [Back to the index](../../README.md#the-50-concepts)
