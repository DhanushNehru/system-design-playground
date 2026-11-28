# 31. Sharding

*Level: Hard*

## 1. One-line definition

Sharding splits one large dataset across several databases, so each holds only a part.

## 2. Everyday analogy

A library with too many books splits them into separate buildings by the first letter of the title.

## 3. Diagram

```mermaid
flowchart LR
    A[App] --> R{Router: hash of user id}
    R --> S1[(Shard 1)]
    R --> S2[(Shard 2)]
    R --> S3[(Shard 3)]
```

## 4. How it works

1. Choose a shard key, such as user id.
2. A router or the app picks the shard from the key, for example by hashing it and taking the remainder.
3. Each shard holds only its share of the data, so data size and write load are spread out.
4. Queries that touch several shards are slower and more complex.
5. A bad key makes a hot shard that gets far more traffic than the others.
6. Changing the number of shards can mean moving a lot of data (see consistent hashing). The demo shows how many keys move with a simple modulo.

## 5. Trade-offs

**Use it when:**

- When one database can no longer handle the data size or the write rate, and simpler fixes (indexes, replicas, caching) are not enough.

**Be careful when:**

- Sharding too early. It adds a lot of complexity.
- Joins and transactions across shards are hard.

## 6. Real-world example

A messaging app stores each user's messages on the shard chosen from the user id.

## 7. AI-era note

Vector databases also shard their embeddings across machines when the collection is too large for one.

## 8. Common interview questions

**Q: What is a shard key?**

A: The field used to decide which shard holds a row.

**Q: What is a hot shard?**

A: One shard that gets much more traffic than the others, often because of a poor key or a very popular item.

**Q: Why is resharding hard?**

A: Changing the number of shards can move a large share of the data.

## Try the demo

From this folder (Python 3.10 or newer, standard library only):

```bash
python demo.py          # prints a clear before/after
python -m unittest test_demo   # run the tests
```

## 9. Links

- [Previous: 30. Authentication and authorization](../../medium/30-authn-authz/README.md)
- [Next: 32. Consistent hashing](../../hard/32-consistent-hashing/README.md)
- [Back to the index](../../README.md#the-50-concepts)
