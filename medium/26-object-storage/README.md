# 26. Object storage

*Level: Medium*

## 1. One-line definition

Object storage keeps files (objects) in a flat, huge, cheap store, accessed by a key over HTTP.

## 2. Everyday analogy

A giant warehouse where each box has a label. You hand over the label and get the box back.

## 3. Diagram

```mermaid
flowchart LR
    A[App] -- "PUT photos/cat.jpg" --> B[(Object storage bucket)]
    A -- "GET photos/cat.jpg" --> B
    B --> C[CDN] --> U[Users]
```

## 4. How it works

1. Data lives in buckets. Each object has a key, the data and some metadata.
2. You read and write whole objects through an HTTP API, rather than editing bytes in the middle.
3. The service usually stores several copies, so it is built to be very durable.
4. It is cheap for large amounts of data, but slower than a database for small lookups.
5. Apps often save the object's key in a database and serve the file through a CDN.
6. Use signed URLs so users can upload or download without making the bucket public.

## 5. Trade-offs

**Use it when:**

- Images, videos, backups, logs, datasets, model files.

**Be careful when:**

- Using it like a database for many tiny, frequent updates.
- Leaving buckets publicly readable by mistake.

## 6. Real-world example

A photo app stores each upload as an object and keeps only its key in the database.

## 7. AI-era note

Training data, model weights and uploaded documents for AI features usually sit in object storage.

## 8. Common interview questions

**Q: How is object storage different from a file system?**

A: It is flat, accessed over HTTP by key, and objects are replaced whole rather than edited in place.

**Q: What goes in the database instead?**

A: The small, structured data, like the object's key and who owns it.

**Q: What is a signed URL?**

A: A temporary link that gives limited access to one object.

## 9. Links

- [Previous: 25. Replication](../../medium/25-replication/README.md)
- [Next: 27. Search indexes (inverted index)](../../medium/27-search-indexes/README.md)
- [Back to the index](../../README.md#the-50-concepts)
