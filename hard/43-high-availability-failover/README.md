# 43. High availability and failover

*Level: Hard*

## 1. One-line definition

High availability means the system keeps working when parts fail. Failover is switching to a backup when something breaks.

## 2. Everyday analogy

A hospital with backup power: when the grid fails, the generator takes over in seconds.

## 3. Diagram

```mermaid
flowchart LR
    U[Users] --> LB{Load balancer}
    LB --> A[Primary]
    LB -. "on failure" .-> B[Standby]
    A -- "replicates data" --> B
```

## 4. How it works

1. Remove single points of failure: run at least two of everything important.
2. Spread copies across failure zones, such as separate data centres in one region, and for bigger risks across regions.
3. Use health checks to detect failure quickly, and automate failover.
4. Active-active runs all copies at once. Active-passive keeps a standby ready.
5. Availability is often quoted in 'nines': 99.9% allows roughly 8.8 hours of downtime a year, while 99.99% allows about 53 minutes.
6. Practise failures with tests and drills, and set targets for how much data you may lose (RPO) and how long recovery may take (RTO).

## 5. Trade-offs

**Use it when:**

- Anything where downtime costs money or trust.

**Be careful when:**

- Paying for extreme availability where a short outage is acceptable.
- Untested failover. A backup that has never been tried may not work.

## 6. Real-world example

A payment service keeps a standby database in another zone and switches over automatically.

## 7. AI-era note

If your product depends on one AI provider, plan a fallback such as a second provider, a smaller model or a cached answer.

## 8. Common interview questions

**Q: What is a single point of failure?**

A: A part whose failure stops the whole system.

**Q: Active-active vs active-passive?**

A: Active-active uses all copies at once. Active-passive keeps a standby that takes over on failure.

**Q: What are RPO and RTO?**

A: RPO is how much data you can afford to lose. RTO is how long you can afford to be down.

## 9. Links

- [Previous: 42. Consensus and leader election](../../hard/42-consensus-leader-election/README.md)
- [Next: 44. Observability (logs, metrics, traces)](../../hard/44-observability/README.md)
- [Back to the index](../../README.md#the-50-concepts)
