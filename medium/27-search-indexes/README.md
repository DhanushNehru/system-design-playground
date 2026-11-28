# 27. Search indexes (inverted index)

*Level: Medium*

## 1. One-line definition

A search index maps each word to the documents that contain it, so search is fast.

## 2. Everyday analogy

The index at the back of a textbook: look up a word and get the page numbers.

## 3. Diagram

```mermaid
flowchart LR
    D1["Doc 1: cache stores data"] --> I
    D2["Doc 2: a CDN is a cache"] --> I
    I["Inverted index<br/>cache: 1, 2<br/>cdn: 2"] --> Q[Search: cache]
    Q --> R[Docs 1 and 2]
```

## 4. How it works

1. Break each document into words (tokens), usually lowercased and without common filler words.
2. For every word, store a list of the documents that contain it.
3. To search, look up each query word and combine the lists, for example by intersection for 'all words'.
4. Real search engines also rank results (for example with TF-IDF or BM25), handle typos and word forms, and spread the index over many machines.
5. Search engines such as Elasticsearch, OpenSearch and Lucene-based tools are built on this idea.
6. The demo builds a tiny inverted index and runs queries.

## 5. Trade-offs

**Use it when:**

- Text search in products, docs and logs.

**Be careful when:**

- Using it as your main database. It is usually a secondary copy that must be kept in sync.
- Expecting exact meaning search. Keyword search does not understand synonyms by itself (see embeddings).

## 6. Real-world example

A recipe site finds all recipes containing both 'lentil' and 'coconut' in milliseconds.

## 7. AI-era note

Modern search often mixes keyword search with vector search, which finds meaning rather than exact words.

## 8. Common interview questions

**Q: What is an inverted index?**

A: A map from each word to the list of documents that contain it.

**Q: Why not search with SQL LIKE?**

A: LIKE usually scans the data, which is slow on large text.

**Q: How does ranking work?**

A: Scoring methods like BM25 weigh how often and how rarely a word appears.

## Try the demo

From this folder (Python 3.10 or newer, standard library only):

```bash
python demo.py          # prints a clear before/after
python -m unittest test_demo   # run the tests
```

## 9. Links

- [Previous: 26. Object storage](../../medium/26-object-storage/README.md)
- [Next: 28. Monolith and microservices](../../medium/28-monolith-microservices/README.md)
- [Back to the index](../../README.md#the-50-concepts)
