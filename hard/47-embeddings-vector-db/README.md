# 47. Embeddings and vector databases

*Level: Hard*

## 1. One-line definition

An embedding is a list of numbers that represents the meaning of a text or image. A vector database stores them and finds the closest ones.

## 2. Everyday analogy

Placing every document on a map, where similar meanings sit close together. To search, you drop a pin and look at what is nearby.

## 3. Diagram

```mermaid
flowchart LR
    T[Text] --> M[Embedding model] --> V["Vector [0.12, -0.4, ...]"]
    V --> DB[(Vector database)]
    Q[Query] --> M2[Embedding model] --> QV[Query vector]
    QV -->|"nearest neighbours"| DB
    DB --> R[Most similar items]
```

## 4. How it works

1. An embedding model turns text into a vector with hundreds or thousands of numbers.
2. Similar meanings produce vectors that point in similar directions.
3. Cosine similarity measures the angle between two vectors. A value near 1 means very similar.
4. A vector database stores the vectors and finds the nearest ones quickly, usually with approximate search, which trades a little accuracy for speed.
5. Use the same embedding model for documents and queries.
6. The demo uses simple word counts as toy vectors, to show the idea of nearest-neighbour search. Real embeddings come from a trained model.

## 5. Trade-offs

**Use it when:**

- Semantic search, recommendations, duplicate detection and retrieval for AI answers.

**Be careful when:**

- Using it when plain keyword search or a SQL filter is enough.
- Mixing embeddings from different models.

## 6. Real-world example

Searching for 'cheap places to eat' also finds a document that says 'budget restaurants'.

## 7. AI-era note

This is the retrieval step in RAG (concept 48): find the passages closest in meaning to the question.

## 8. Common interview questions

**Q: What is an embedding?**

A: A vector of numbers that captures the meaning of content.

**Q: What does cosine similarity measure?**

A: How close in direction two vectors are, which reflects similarity of meaning.

**Q: Why approximate nearest neighbour search?**

A: Comparing against every vector is slow at scale, so indexes find near matches faster.

## Try the demo

From this folder (Python 3.10 or newer, standard library only):

```bash
python demo.py          # prints a clear before/after
python -m unittest test_demo   # run the tests
```

## 9. Links

- [Previous: 46. Least privilege and defence in depth](../../hard/46-least-privilege-defence-in-depth/README.md)
- [Next: 48. RAG (retrieval-augmented generation)](../../hard/48-rag/README.md)
- [Back to the index](../../README.md#the-50-concepts)
