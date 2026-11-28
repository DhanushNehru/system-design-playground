# 9. Back-of-the-envelope math

*Level: Easy*

## 1. One-line definition

Quick, rough calculations that tell you the size of a system before you design it.

## 2. Everyday analogy

Estimating how many pizzas to order for a party: you do not need an exact number, just the right ballpark.

## 3. Diagram

```mermaid
flowchart LR
    U[Users per day] --> R[Requests per second]
    R --> S[Servers needed]
    U --> D[Data stored per year]
```

## 4. How it works

1. Start with users per day and how many actions each one does.
2. Divide daily requests by 86,400 seconds in a day to get average requests per second.
3. Multiply by a peak factor (often 2 to 5) because traffic is uneven.
4. Multiply writes by their size to estimate storage per day or year.
5. Round numbers on purpose and write down your assumptions.
6. Use the result to choose what to build: one database or many, cache or no cache.

## 5. Trade-offs

**Use it when:**

- At the start of any design, and in interviews.
- To sanity check whether an idea is realistic.

**Be careful when:**

- Treating the answer as exact. It is only a guide to the order of magnitude.
- Hiding assumptions. Always say what you assumed.

## 6. Real-world example

A small chat app with one million daily users and 40 requests each is about 460 requests per second on average.

## 7. AI-era note

For AI features, also estimate tokens: requests per day times tokens per request gives you cost and rate limits.

## 8. Common interview questions

**Q: How many seconds are in a day?**

A: 86,400, often rounded to about 100,000 for quick math.

**Q: Why multiply by a peak factor?**

A: Traffic is not flat. Systems must handle the busy hour, not just the average.

**Q: Why bother with rough numbers?**

A: They show quickly whether you need a single server or a distributed design.

## Try the demo

From this folder (Python 3.10 or newer, standard library only):

```bash
python demo.py          # prints a clear before/after
python -m unittest test_demo   # run the tests
```

## 9. Links

- [Previous: 8. Latency and throughput](../../easy/08-latency-throughput/README.md)
- [Next: 10. Proxies (forward and reverse)](../../easy/10-proxies/README.md)
- [Back to the index](../../README.md#the-50-concepts)
