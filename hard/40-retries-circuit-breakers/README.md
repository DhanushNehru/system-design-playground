# 40. Retries, backoff and circuit breakers

*Level: Hard*

## 1. One-line definition

Retries try a failed call again, backoff spaces the tries out, and a circuit breaker stops calling a service that keeps failing.

## 2. Everyday analogy

If a shop is busy, you wait a bit longer each time before returning. If it has been closed all week, you stop going until it reopens.

## 3. Diagram

```mermaid
stateDiagram-v2
    [*] --> Closed
    Closed --> Open: too many failures
    Open --> HalfOpen: after cooldown
    HalfOpen --> Closed: test call succeeds
    HalfOpen --> Open: test call fails
```

## 4. How it works

1. Some failures are brief, so retrying can help.
2. Exponential backoff waits longer after each failure (for example 0.5s, 1s, 2s, 4s). Adding random jitter stops many clients retrying at the same moment.
3. Cap the number of retries, and only retry things that are safe to repeat (see idempotency).
4. A circuit breaker counts failures. When there are too many, it opens and fails fast without calling the service.
5. After a cooldown it lets a test request through (half-open). If that works, it closes again.
6. Together they protect a struggling service from a flood of retries.

## 5. Trade-offs

**Use it when:**

- Any call to another service, database or API over a network.

**Be careful when:**

- Retrying without limits, which can turn a small outage into a big one.
- Retrying errors that will never succeed, like 'invalid input'.

## 6. Real-world example

A checkout page stops calling a failing recommendations service and just hides it, so the buy button still works.

## 7. AI-era note

LLM APIs often return rate-limit or overload errors. Retry with backoff, honour Retry-After, and fall back to another model or a cached answer.

## 8. Common interview questions

**Q: Why add jitter?**

A: So many clients do not all retry at the same instant.

**Q: What are the circuit breaker states?**

A: Closed (normal), open (failing fast) and half-open (testing).

**Q: What can go wrong with retries?**

A: Duplicates if the action is not idempotent, and extra load on a service that is already struggling.

## Try the demo

From this folder (Python 3.10 or newer, standard library only):

```bash
python demo.py          # prints a clear before/after
python -m unittest test_demo   # run the tests
```

The demo prints the waits for three clients with plain exponential backoff (they all retry at the same moments) and then with "full jitter", where each wait is a random amount between 0 and the backoff delay. A seeded `random.Random` keeps the output the same on every run.

## 9. Links

- [Previous: 39. Idempotency](../../hard/39-idempotency/README.md)
- [Next: 41. Distributed transactions and sagas](../../hard/41-sagas/README.md)
- [Back to the index](../../README.md#the-50-concepts)
