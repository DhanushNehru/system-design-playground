# 18. Cache eviction and TTL

*Level: Medium*

## 1. One-line definition

Eviction decides what to remove when a cache is full. TTL (time to live) removes items after a set time.

## 2. Everyday analogy

A small fridge: when it is full, you throw out what you have not touched in the longest time (LRU). Food also has a use-by date (TTL).

## 3. Diagram

```mermaid
flowchart LR
    N[New item arrives] --> F{Cache full?}
    F -- No --> S[Store it]
    F -- Yes --> E[Evict least recently used]
    E --> S
    T[Timer] -->|"TTL passed"| X[Remove expired item]
```

## 4. How it works

1. LRU (least recently used) removes the item that has gone unused the longest.
2. Other policies exist: LFU (least frequently used), FIFO (oldest first).
3. TTL gives each item an expiry time, which limits how stale it can get.
4. Use both: TTL for freshness, eviction for memory limits.
5. A common trick is to add a little random jitter to TTLs so many items do not expire at once.
6. The demo builds a small LRU cache with TTL.

## 5. Trade-offs

**Use it when:**

- LRU for most general caches.
- TTL whenever data goes out of date.

**Be careful when:**

- Too short a TTL gives a low hit rate. Too long gives stale data.
- Many keys expiring together can send a flood to the database (a cache stampede).

## 6. Real-world example

A news site gives its front page a one-minute TTL, so it stays fresh and still absorbs traffic.

## 7. AI-era note

Cached AI answers might use a longer TTL for facts that rarely change, and a short one for time-sensitive questions.

## 8. Common interview questions

**Q: What does LRU stand for and do?**

A: Least recently used. It evicts the item that was used longest ago.

**Q: Why use a TTL?**

A: To limit how old cached data can be.

**Q: What is a cache stampede?**

A: Many requests miss at once, often after a popular item expires, and hit the database together.

## Try the demo

From this folder (Python 3.10 or newer, standard library only):

```bash
python demo.py          # prints a clear before/after
python -m unittest test_demo   # run the tests
```

## 9. Links

- [Previous: 17. Cache strategies](../../medium/17-cache-strategies/README.md)
- [Next: 19. Rate limiting](../../medium/19-rate-limiting/README.md)
- [Back to the index](../../README.md#the-50-concepts)
