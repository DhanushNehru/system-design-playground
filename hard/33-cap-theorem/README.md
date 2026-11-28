# 33. CAP theorem

*Level: Hard*

## 1. One-line definition

When a network splits, a distributed system must choose between staying consistent and staying available.

## 2. Everyday analogy

Two bank branches lose their phone line. They can refuse customers until they can talk again (consistent), or keep serving and risk disagreeing (available).

## 3. Diagram

```mermaid
flowchart TB
    P{Network partition happens} --> C[Choose consistency: reject some requests]
    P --> A[Choose availability: answer, maybe with stale data]
```

## 4. How it works

1. C is consistency: every read sees the latest write.
2. A is availability: every request to a working node gets an answer.
3. P is partition tolerance: the system keeps working when the network between nodes breaks.
4. Networks do fail, so in practice P is a given. The real choice is between C and A during a partition.
5. When there is no partition, you can have both. A related idea, PACELC, adds that even without partitions you trade latency against consistency.
6. Different parts of one product can choose differently.

## 5. Trade-offs

**Use it when:**

- As a way to think about trade-offs when you choose or design a distributed database.

**Be careful when:**

- Treating it as a label for a whole database. Many systems are tunable, and behaviour depends on settings.
- Reading it as 'pick any two' without noticing that partitions are unavoidable.

## 6. Real-world example

A shopping cart can stay available and merge later. A seat booking system usually prefers consistency so it never sells one seat twice.

## 7. AI-era note

A recommendation or a chat history feed can accept slightly old data (availability). Billing and quota counters usually cannot.

## 8. Common interview questions

**Q: What does CAP say?**

A: During a network partition, you must choose between consistency and availability.

**Q: Why is partition tolerance not really optional?**

A: Networks can fail, so distributed systems must handle it.

**Q: Give an example where you would choose availability.**

A: A social feed or a shopping cart, where slightly stale data is acceptable.

## 9. Links

- [Previous: 32. Consistent hashing](../../hard/32-consistent-hashing/README.md)
- [Next: 34. Consistency models](../../hard/34-consistency-models/README.md)
- [Back to the index](../../README.md#the-50-concepts)
