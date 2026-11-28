# 25. Replication

*Level: Medium*

## 1. One-line definition

Replication keeps copies of the same data on several machines.

## 2. Everyday analogy

Keeping spare copies of an important document in different places.

## 3. Diagram

```mermaid
flowchart LR
    W[Writes] --> L[(Leader)]
    L -- copies changes --> F1[(Follower 1)]
    L -- copies changes --> F2[(Follower 2)]
    R[Reads] --> F1
    R --> F2
```

## 4. How it works

1. In a common setup, one leader accepts writes and followers copy its changes.
2. Reads can be spread over followers, which helps read-heavy apps.
3. If the leader fails, a follower can be promoted (see failover).
4. Copying takes time. With asynchronous replication, a follower can briefly be behind (replication lag).
5. Synchronous replication waits for followers to confirm, so it is safer but slower.
6. Some systems allow several leaders, which needs rules for conflicting writes.

## 5. Trade-offs

**Use it when:**

- To survive machine failures and to scale reads.

**Be careful when:**

- Replicas do not replace backups. A bad delete is copied too.
- Reading your own write from a lagging follower can show stale data.

## 6. Real-world example

A social app reads profiles from followers, and sends profile edits to the leader.

## 7. AI-era note

Replicate stored documents and embeddings so that retrieval stays available if one node fails.

## 8. Common interview questions

**Q: What is replication lag?**

A: The delay before a change on the leader appears on a follower.

**Q: Is replication a backup?**

A: No. Mistakes and deletions are replicated too, so you still need backups.

**Q: What is the benefit of replicas?**

A: Better availability, and more read capacity.

## 9. Links

- [Previous: 24. Indexes](../../medium/24-indexes/README.md)
- [Next: 26. Object storage](../../medium/26-object-storage/README.md)
- [Back to the index](../../README.md#the-50-concepts)
