# 16. Caching

*Level: Medium*

## 1. One-line definition

Caching means keeping a copy of data somewhere faster so you do not have to fetch or compute it again.

## 2. Everyday analogy

Keeping your most-used spices on the counter instead of walking to the pantry each time.

## 3. Diagram

```mermaid
flowchart LR
    A[App] --> C{In cache?}
    C -- Yes --> H[Return fast]
    C -- No --> D[(Database)]
    D --> F[Save in cache]
    F --> H
```

## 4. How it works

1. Pick data that is read often and changes rarely.
2. Store it in a fast place: memory in the app, a shared cache like Redis, or a CDN.
3. On each request, look in the cache first (a hit). If it is missing (a miss), load from the source and store it.
4. The hit rate tells you how useful the cache is.
5. Decide how stale the data may get, and when to refresh or remove it.
6. There are only two hard things here: knowing when data is out of date, and choosing what to keep.

## 5. Trade-offs

**Use it when:**

- Popular reads, expensive calculations, slow external calls.
- To reduce load on databases.

**Be careful when:**

- Data that must always be exactly current, like an account balance during a payment.
- A cache that nobody monitors can quietly serve wrong data.

## 6. Real-world example

A delivery app caches the restaurant menu, since thousands of people view it for every change.

## 7. AI-era note

You can cache LLM answers for repeated questions, or cache expensive embeddings, to save time and money.

## 8. Common interview questions

**Q: What is a cache hit rate?**

A: The share of requests answered from the cache. Higher is usually better.

**Q: What is the downside of caching?**

A: Data can be stale, and you must manage invalidation.

**Q: What should you cache first?**

A: Data that is read a lot, changes rarely, and is costly to get.

## Try the demo

From this folder (Python 3.10 or newer, standard library only):

```bash
python demo.py          # prints a clear before/after
python -m unittest test_demo   # run the tests
```

## 9. Links

- [Previous: 15. CDN](../../medium/15-cdn/README.md)
- [Next: 17. Cache strategies](../../medium/17-cache-strategies/README.md)
- [Back to the index](../../README.md#the-50-concepts)
