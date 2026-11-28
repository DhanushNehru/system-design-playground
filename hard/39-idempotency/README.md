# 39. Idempotency

*Level: Hard*

## 1. One-line definition

An operation is idempotent if doing it several times has the same effect as doing it once.

## 2. Everyday analogy

Pressing the elevator button again does not call a second elevator.

## 3. Diagram

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Payment API
    C->>S: Pay 30 (key=abc)
    S-->>C: Charged
    C->>S: Pay 30 (key=abc) retry
    S-->>C: Same result, no second charge
```

## 4. How it works

1. Networks fail, so clients retry. A retry can create a duplicate, such as a double payment.
2. The client sends a unique idempotency key with the request.
3. The server saves the key together with the result. If the same key arrives again, it returns the saved result instead of repeating the work.
4. Keys should expire after a sensible time, and be tied to the same request contents.
5. Some operations are naturally idempotent: setting a value, deleting by id. 'Add 10 to the balance' is not.
6. The demo makes a double 'pay' request and charges once.

## 5. Trade-offs

**Use it when:**

- Payments, order creation, sending notifications, any retried or queued work.

**Be careful when:**

- Assuming a retry is harmless without checking.

## 6. Real-world example

You tap Pay twice on a slow connection, and are charged once.

## 7. AI-era note

AI agents that retry tool calls must use idempotent actions, so a retry does not send two emails or create two tickets.

## 8. Common interview questions

**Q: What is an idempotency key?**

A: A unique id the client sends so the server can recognise a retry of the same request.

**Q: Is HTTP GET idempotent?**

A: By design, yes: reading should not change data. PUT and DELETE are meant to be idempotent too, while POST is usually not.

**Q: Why is it important with queues?**

A: Messages can be delivered more than once, so handlers must handle repeats safely.

## Try the demo

From this folder (Python 3.10 or newer, standard library only):

```bash
python demo.py          # prints a clear before/after
python -m unittest test_demo   # run the tests
```

## 9. Links

- [Previous: 38. Service discovery](../../hard/38-service-discovery/README.md)
- [Next: 40. Retries, backoff and circuit breakers](../../hard/40-retries-circuit-breakers/README.md)
- [Back to the index](../../README.md#the-50-concepts)
