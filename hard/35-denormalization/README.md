# 35. Denormalization

*Level: Hard*

## 1. One-line definition

Denormalization means storing the same data in more than one place, or pre-combining it, to make reads faster.

## 2. Everyday analogy

Writing the customer's name on every receipt, instead of looking in the customer book each time.

## 3. Diagram

```mermaid
flowchart LR
    subgraph Normalized
      O1[Orders: customer_id] --> C1[Customers: name]
    end
    subgraph Denormalized
      O2[Orders: customer_id + customer_name]
    end
```

## 4. How it works

1. Normalized data stores each fact once and uses joins to combine tables. It is clean, but joins can be slow at scale.
2. Denormalized data copies facts into the place they are read, so one lookup returns everything.
3. Reads get faster and simpler, particularly when joins are expensive or impossible, such as across shards.
4. The cost is extra storage and the job of keeping copies in sync when the original changes.
5. Typical methods: update copies in the same transaction, update through events, or rebuild them in the background.
6. Start normalized, and denormalize where measurements show a need.

## 5. Trade-offs

**Use it when:**

- Read-heavy paths, feeds, dashboards, and NoSQL data models.

**Be careful when:**

- Data that changes often and must always agree everywhere.
- Doing it everywhere by habit.

## 6. Real-world example

A feed stores the author's display name inside each post, so showing a page needs no extra lookups.

## 7. AI-era note

Pre-computed summaries and stored embeddings are forms of denormalization: you pay once to compute, then read cheaply.

## 8. Common interview questions

**Q: What is the trade-off of denormalization?**

A: Faster reads in exchange for more storage and more work to keep copies consistent.

**Q: When would you avoid it?**

A: When data changes often and every copy must match exactly.

**Q: Why does sharding often lead to denormalization?**

A: Joins across shards are costly, so related data is stored together.

## 9. Links

- [Previous: 34. Consistency models](../../hard/34-consistency-models/README.md)
- [Next: 36. Pub/sub and event-driven design](../../hard/36-pubsub-event-driven/README.md)
- [Back to the index](../../README.md#the-50-concepts)
