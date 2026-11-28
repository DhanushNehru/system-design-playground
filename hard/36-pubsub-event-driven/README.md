# 36. Pub/sub and event-driven design

*Level: Hard*

## 1. One-line definition

In pub/sub, publishers announce events to a topic, and every subscriber of that topic gets a copy.

## 2. Everyday analogy

A radio station broadcasts, and anyone tuned in hears it. The station does not know who is listening.

## 3. Diagram

```mermaid
flowchart LR
    P[Order service] -- "order.placed" --> T{{Topic}}
    T --> E[Email service]
    T --> I[Inventory service]
    T --> A[Analytics]
```

## 4. How it works

1. A service publishes an event, such as 'order placed', to a topic on a broker.
2. Each interested service subscribes and receives its own copy.
3. Publishers and subscribers do not know each other, so you can add a new subscriber without changing the publisher.
4. A queue gives each message to one worker. Pub/sub gives each message to every subscriber.
5. Brokers often keep events for a while so slow or new subscribers can catch up.
6. Expect duplicates and out-of-order events, and make handlers safe to repeat.

## 5. Trade-offs

**Use it when:**

- When several services must react to the same thing, or you want loose coupling.

**Be careful when:**

- Flows that need an immediate answer.
- Hard-to-trace chains of events with no monitoring.

## 6. Real-world example

When an order is placed, email, inventory and analytics each react on their own.

## 7. AI-era note

Events like 'document uploaded' can trigger parsing, embedding and indexing steps for an AI search feature.

## 8. Common interview questions

**Q: How is pub/sub different from a queue?**

A: A queue delivers each message to one consumer. Pub/sub delivers each message to all subscribers.

**Q: What is a benefit of event-driven design?**

A: Loose coupling: you can add reactions without changing the sender.

**Q: What should handlers be ready for?**

A: Duplicate and out-of-order events.

## Try the demo

From this folder (Python 3.10 or newer, standard library only):

```bash
python demo.py          # prints a clear before/after
python -m unittest test_demo   # run the tests
```

## 9. Links

- [Previous: 35. Denormalization](../../hard/35-denormalization/README.md)
- [Next: 37. Batch and stream processing](../../hard/37-batch-stream/README.md)
- [Back to the index](../../README.md#the-50-concepts)
