# 22. SQL and NoSQL

*Level: Medium*

## 1. One-line definition

SQL databases store data in tables with strict relationships. NoSQL is a family of databases that store data in other shapes, such as documents, key-value pairs or graphs.

## 2. Everyday analogy

SQL is a well-organised spreadsheet system with rules. NoSQL is a set of flexible folders, where each folder can look different.

## 3. Diagram

```mermaid
flowchart LR
    subgraph SQL
      T1[Users table] --- T2[Orders table]
    end
    subgraph NoSQL
      K[Key-value] ~~~ Doc[Documents] ~~~ G[Graph]
    end
```

## 4. How it works

1. SQL databases use tables, rows and a fixed schema, and you can join tables with a query language.
2. They usually give strong guarantees about correct data (see ACID).
3. NoSQL databases come in kinds: key-value, document, wide-column and graph. Each is tuned for a different job.
4. Many NoSQL systems make it easier to spread data across many machines, and some trade away some guarantees to do it.
5. Today the lines are blurry: many SQL databases store JSON, and many NoSQL ones offer transactions.
6. Start from your data and queries, not from a trend.

## 5. Trade-offs

**Use it when:**

- SQL: structured data with relationships, reports, transactions.
- NoSQL: flexible or huge data, simple access by key, very high write rates.

**Be careful when:**

- Choosing NoSQL only because it sounds modern.
- Using SQL for data that is far too big or too flexible for one machine, without a plan.

## 6. Real-world example

A delivery app keeps orders and payments in SQL, and the live location of drivers in a key-value store.

## 7. AI-era note

Vector databases (see concept 47) are a newer kind of store built for similarity search over embeddings.

## 8. Common interview questions

**Q: When would you pick SQL?**

A: When data is structured, relationships matter and you need strong correctness, like orders and payments.

**Q: Is NoSQL always faster?**

A: No. It depends on the workload and the data model.

**Q: Can one system use both?**

A: Yes, and that is common. Use each where it fits best.

## 9. Links

- [Previous: 21. Autoscaling](../../medium/21-autoscaling/README.md)
- [Next: 23. ACID](../../medium/23-acid/README.md)
- [Back to the index](../../README.md#the-50-concepts)
