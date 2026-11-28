# 34. Consistency models

*Level: Hard*

## 1. One-line definition

Rules that say what a reader may see after a write: strong consistency shows the latest value, eventual consistency shows it after a delay.

## 2. Everyday analogy

Strong: everyone reads from the same live whiteboard. Eventual: everyone has their own copy of the notes, and the copies get updated one by one.

## 3. Diagram

```mermaid
sequenceDiagram
    participant W as Writer
    participant L as Leader
    participant F as Follower
    participant R as Reader
    W->>L: write x = 2
    R->>F: read x
    F-->>R: x = 1 (stale)
    L-->>F: replicate x = 2
    R->>F: read x
    F-->>R: x = 2
```

## 4. How it works

1. Strong consistency: after a write finishes, all later reads see it. It usually costs more latency and coordination.
2. Eventual consistency: if no new writes arrive, all copies converge to the same value. Reads may be stale for a while.
3. In between there are useful guarantees, such as read-your-writes (you always see your own updates) and monotonic reads (you never see time go backwards).
4. Pick per feature: money needs strong, a like counter can be eventual.
5. The demo shows a follower that is briefly stale and then catches up.

## 5. Trade-offs

**Use it when:**

- Strong: payments, inventory, anything with strict rules.
- Eventual: feeds, counters, caches, analytics.

**Be careful when:**

- Using eventual consistency where users will notice and be harmed by old data.
- Paying for strong consistency everywhere when only a few places need it.

## 6. Real-world example

After you change your profile photo, you see the new one at once (read-your-writes), while friends may see it a few seconds later.

## 7. AI-era note

Search indexes and embedding stores are usually updated a little after the source data, so new documents may take time to appear in AI answers.

## 8. Common interview questions

**Q: What is eventual consistency?**

A: Copies may disagree briefly, but they converge if writes stop.

**Q: What is read-your-writes?**

A: A guarantee that you always see your own latest updates.

**Q: When is strong consistency worth it?**

A: When wrong or stale data causes real harm, like double-selling a seat.

## Try the demo

From this folder (Python 3.10 or newer, standard library only):

```bash
python demo.py          # prints a clear before/after
python -m unittest test_demo   # run the tests
```

## 9. Links

- [Previous: 33. CAP theorem](../../hard/33-cap-theorem/README.md)
- [Next: 35. Denormalization](../../hard/35-denormalization/README.md)
- [Back to the index](../../README.md#the-50-concepts)
