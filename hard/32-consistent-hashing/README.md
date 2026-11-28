# 32. Consistent hashing

*Level: Hard*

## 1. One-line definition

A way to assign keys to nodes so that adding or removing a node moves only a small share of the keys.

## 2. Everyday analogy

Guests sit around a round table, and each takes the next free seat clockwise. A new guest only affects their neighbours.

## 3. Diagram

```mermaid
flowchart LR
    subgraph Ring
      N1((Node A)) --- N2((Node B)) --- N3((Node C)) --- N1
    end
    K[Key] -->|"first node clockwise"| N2
```

## 4. How it works

1. Hash both nodes and keys onto the same circle of numbers (the ring).
2. A key belongs to the first node found going clockwise from the key.
3. If a node is added, it takes over only the keys between it and the previous node. If a node is removed, its keys go to the next node.
4. With plain modulo hashing, changing the node count remaps most keys.
5. Real systems give each node many virtual nodes on the ring to spread the load evenly.
6. The demo compares both methods when a fifth node joins.

## 5. Trade-offs

**Use it when:**

- Distributed caches, sharded databases and any system that adds or removes nodes often.

**Be careful when:**

- Using it for a fixed set of nodes that never changes: simple modulo is fine then.
- Forgetting virtual nodes, which can leave the load uneven.

## 6. Real-world example

A cache cluster adds a server for a busy season, and most cached items stay where they were.

## 7. AI-era note

Routing requests for the same user or prompt prefix to the same model server can reuse cached work. Consistent hashing helps keep that stable as servers change.

## 8. Common interview questions

**Q: What problem does consistent hashing solve?**

A: It avoids moving most keys when nodes are added or removed.

**Q: What are virtual nodes?**

A: Many points on the ring for one real node, to spread load more evenly.

**Q: Roughly how many keys move when one node is added to N nodes?**

A: About 1 in (N+1) of the keys: the fair share of the new node.

## Try the demo

From this folder (Python 3.10 or newer, standard library only):

```bash
python demo.py          # prints a clear before/after
python -m unittest test_demo   # run the tests
```

## 9. Links

- [Previous: 31. Sharding](../../hard/31-sharding/README.md)
- [Next: 33. CAP theorem](../../hard/33-cap-theorem/README.md)
- [Back to the index](../../README.md#the-50-concepts)
