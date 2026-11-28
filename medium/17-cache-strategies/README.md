# 17. Cache strategies

*Level: Medium*

## 1. One-line definition

Rules for how data moves between the app, the cache and the database: cache-aside, write-through and write-back.

## 2. Everyday analogy

Cache-aside: check the notebook, and if the answer is missing, look it up and write it down. Write-through: update the notebook and the filing cabinet together. Write-back: jot it in the notebook now and file it later.

## 3. Diagram

```mermaid
flowchart TB
    subgraph Cache-aside
      A1[App] --> A2{Cache?}
      A2 -- miss --> A3[(DB)]
      A3 --> A2
    end
    subgraph Write-through
      B1[App] --> B2[Cache] --> B3[(DB)]
    end
    subgraph Write-back
      C1[App] --> C2[Cache] -. later .-> C3[(DB)]
    end
```

## 4. How it works

1. Cache-aside: the app reads the cache, and on a miss loads from the database and fills the cache. It is the most common pattern.
2. Write-through: every write goes to the cache and the database together. Data stays consistent, but writes are slower.
3. Write-back: writes go to the cache first and are saved to the database later in batches. It is fast, but you can lose recent writes if the cache fails.
4. Run the demo to see how many database writes each approach makes.

## 5. Trade-offs

**Use it when:**

- Cache-aside: read-heavy data.
- Write-through: when freshness and safety matter.
- Write-back: very write-heavy workloads that can tolerate small risks.

**Be careful when:**

- Write-back for data you cannot afford to lose, like payments.
- Cache-aside can serve stale data until the entry expires or is deleted.

## 6. Real-world example

A game keeps player scores in a cache and writes them to the database every few seconds (write-back).

## 7. AI-era note

Cache-aside works well for stored AI answers: look up the question, and only call the model on a miss.

## 8. Common interview questions

**Q: Which strategy risks losing data?**

A: Write-back, because data sits in the cache until it is flushed.

**Q: What is cache-aside?**

A: The app manages the cache: check it first, and on a miss load from the database and store the result.

**Q: Why not always use write-through?**

A: Each write pays for two writes, which can be slower.

## Try the demo

From this folder (Python 3.10 or newer, standard library only):

```bash
python demo.py          # prints a clear before/after
python -m unittest test_demo   # run the tests
```

## 9. Links

- [Previous: 16. Caching](../../medium/16-caching/README.md)
- [Next: 18. Cache eviction and TTL](../../medium/18-cache-eviction-ttl/README.md)
- [Back to the index](../../README.md#the-50-concepts)
