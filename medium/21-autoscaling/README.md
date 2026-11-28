# 21. Autoscaling

*Level: Medium*

## 1. One-line definition

Autoscaling automatically adds or removes servers as demand changes.

## 2. Everyday analogy

A restaurant that calls in extra staff when it gets busy and sends them home when it is quiet.

## 3. Diagram

```mermaid
flowchart LR
    M[Metrics: CPU, queue length] --> P{Policy}
    P -- "too busy" --> U[Add servers]
    P -- "too quiet" --> D[Remove servers]
```

## 4. How it works

1. Choose a metric to watch, such as CPU use, request count or queue length.
2. Set rules: for example, add servers if CPU stays above 70% for a few minutes.
3. New servers take time to start, so scaling is not instant.
4. Set a minimum and maximum, so you always have some capacity and never overspend.
5. Cooldown periods stop the system from adding and removing servers too fast.

## 5. Trade-offs

**Use it when:**

- Traffic that varies through the day or in spikes.
- To pay only for what you use.

**Be careful when:**

- Slow-starting servers may be too late for a sudden spike. Keep a buffer or pre-scale for known events.
- Stateful services are hard to autoscale.

## 6. Real-world example

A ticket site scales up before a big on-sale and back down afterwards.

## 7. AI-era note

GPU capacity is costly and slow to add, so scaling AI serving often watches queue length and keeps some warm capacity.

## 8. Common interview questions

**Q: Why set a maximum?**

A: To cap cost and to avoid runaway scaling caused by a bug or attack.

**Q: Why might autoscaling react too slowly?**

A: New servers need time to start and warm up.

**Q: Which metric would you use for a queue worker?**

A: Queue length or the age of the oldest message is often a good fit.

## 9. Links

- [Previous: 20. API gateway](../../medium/20-api-gateway/README.md)
- [Next: 22. SQL and NoSQL](../../medium/22-sql-nosql/README.md)
- [Back to the index](../../README.md#the-50-concepts)
