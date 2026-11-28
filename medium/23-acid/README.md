# 23. ACID

*Level: Medium*

## 1. One-line definition

ACID is a set of four guarantees that make database transactions reliable: Atomicity, Consistency, Isolation, Durability.

## 2. Everyday analogy

A bank transfer: either both the withdrawal and the deposit happen, or neither does.

## 3. Diagram

```mermaid
flowchart LR
    S[Start transaction] --> W1[Take 50 from Ana]
    W1 --> W2[Give 50 to Ben]
    W2 --> C{All steps OK?}
    C -- Yes --> OK[Commit: save everything]
    C -- No --> RB[Rollback: undo everything]
```

## 4. How it works

1. Atomicity: a transaction is all or nothing.
2. Consistency: a transaction moves the database from one valid state to another, following its rules (such as 'balance cannot be negative').
3. Isolation: transactions running at the same time do not corrupt each other. Databases offer several isolation levels that trade strictness for speed.
4. Durability: once a transaction is committed, it stays saved even after a crash, usually thanks to a write-ahead log.
5. Many SQL databases provide ACID transactions.

## 5. Trade-offs

**Use it when:**

- Money, inventory, bookings, anything where partial updates would be wrong.

**Be careful when:**

- Strict isolation can reduce speed under heavy load.
- ACID across several databases or services is hard, which is why patterns like sagas exist.

## 6. Real-world example

When you buy the last concert ticket, ACID makes sure two people cannot both get it.

## 7. AI-era note

Keep payments and entitlements (who paid for which AI plan) in an ACID store, even if chat history lives elsewhere.

## 8. Common interview questions

**Q: What does atomicity mean?**

A: A transaction either fully happens or not at all.

**Q: What does durability mean?**

A: After a commit, the data survives crashes and restarts.

**Q: What does isolation protect against?**

A: Concurrent transactions seeing or overwriting each other's half-finished work.

## 9. Links

- [Previous: 22. SQL and NoSQL](../../medium/22-sql-nosql/README.md)
- [Next: 24. Indexes](../../medium/24-indexes/README.md)
- [Back to the index](../../README.md#the-50-concepts)
