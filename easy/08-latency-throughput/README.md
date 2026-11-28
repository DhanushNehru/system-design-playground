# 8. Latency and throughput

*Level: Easy*

## 1. One-line definition

Latency is how long one request takes. Throughput is how many requests you can handle per second.

## 2. Everyday analogy

A highway: latency is how long one car takes to drive the road. Throughput is how many cars pass per minute.

## 3. Diagram

```mermaid
flowchart LR
    R[Request sent] -->|"latency: 120 ms"| X[Response received]
    Q[Many requests] -->|"throughput: 500 per second"| Y[Handled]
```

## 4. How it works

1. Latency is measured in time (milliseconds). Throughput is measured in work per time (requests per second).
2. They are related but different: a system can have high throughput and still feel slow for one user.
3. Averages hide problems. Teams often look at percentiles such as p95 and p99, the slowest 5% or 1% of requests.
4. Latency comes from distance, computation, waiting for databases and queues, and network hops.
5. Common fixes: caching, moving data closer to users, fewer round trips, and doing work in parallel.

## 5. Trade-offs

**Use it when:**

- Set targets, such as 'p99 under 300 ms', before you optimise.
- Measure first, then fix the biggest delay.

**Be careful when:**

- Do not chase the average only. A few very slow requests can ruin the experience.
- Trading latency for throughput (such as batching) can be right or wrong depending on the goal.

## 6. Real-world example

A delivery app's search feels slow when the p99 is three seconds, even if the average is 200 ms.

## 7. AI-era note

For AI replies, people often track time to first token (how soon text starts) and tokens per second (how fast it flows).

## 8. Common interview questions

**Q: What is the difference between latency and throughput?**

A: Latency is the time for one request. Throughput is how many requests finish per unit of time.

**Q: Why use p99 instead of the average?**

A: Averages hide slow outliers. p99 shows what your unluckiest users experience.

**Q: Name two ways to reduce latency.**

A: Cache results, and put servers or content closer to users.

## 9. Links

- [Previous: 7. Real-time connections (WebSockets)](../../easy/07-websockets/README.md)
- [Next: 9. Back-of-the-envelope math](../../easy/09-back-of-envelope/README.md)
- [Back to the index](../../README.md#the-50-concepts)
