# 24. Indexes

*Level: Medium*

## 1. One-line definition

An index is an extra data structure that helps a database find rows quickly without scanning the whole table.

## 2. Everyday analogy

The index at the back of a book: you jump to the right page instead of reading every page.

## 3. Diagram

```mermaid
flowchart LR
    Q["Find user 5000"] --> I[Index: sorted lookup]
    I --> R[Row location]
    R --> T[(Table)]
```

## 4. How it works

1. Without an index, the database reads every row (a full scan).
2. With an index on a column, it can find matching rows in a few steps. Many databases use B-tree indexes for this.
3. Indexes take storage and slow down writes, because each insert or update must update them too.
4. Index the columns you filter, sort or join on often.
5. Check query plans (EXPLAIN) to see whether an index is used.
6. The demo compares a full scan with a sorted-index lookup over 200,000 rows.

## 5. Trade-offs

**Use it when:**

- Columns used in WHERE, JOIN and ORDER BY on large tables.

**Be careful when:**

- Indexing every column. Each one has a cost.
- Indexes on tiny tables, or on columns with few distinct values, often do little.

## 6. Real-world example

Searching orders by customer id becomes fast after adding an index on that column.

## 7. AI-era note

Vector indexes work on a similar idea for embeddings, using approximate search to avoid comparing every vector.

## 8. Common interview questions

**Q: Why do indexes slow writes?**

A: Each write must also update the index.

**Q: What is a full table scan?**

A: Reading every row to find matches.

**Q: Which columns deserve an index?**

A: Ones used often in filters, joins and sorting, on tables big enough for it to matter.

## Try the demo

From this folder (Python 3.10 or newer, standard library only):

```bash
python demo.py          # prints a clear before/after
python -m unittest test_demo   # run the tests
```

## 9. Links

- [Previous: 23. ACID](../../medium/23-acid/README.md)
- [Next: 25. Replication](../../medium/25-replication/README.md)
- [Back to the index](../../README.md#the-50-concepts)
