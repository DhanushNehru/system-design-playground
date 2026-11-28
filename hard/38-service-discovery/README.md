# 38. Service discovery

*Level: Hard*

## 1. One-line definition

Service discovery lets services find the current address of other services, even as instances come and go.

## 2. Everyday analogy

A company directory that is updated automatically as people change desks.

## 3. Diagram

```mermaid
flowchart LR
    S1[Orders instance] -- "register" --> R[(Registry)]
    S2[Orders instance] -- "register" --> R
    C[Checkout service] -- "where is Orders?" --> R
    R -- "addresses" --> C
```

## 4. How it works

1. When an instance starts, it registers its address in a registry. It sends regular heartbeats, and is removed if they stop.
2. A client asks the registry (client-side discovery), or asks a load balancer or proxy that already knows (server-side discovery).
3. Addresses change often in cloud setups, so hard-coding them breaks.
4. DNS can be used for discovery, but caching can delay changes.
5. Platforms such as Kubernetes provide built-in service names and discovery.

## 5. Trade-offs

**Use it when:**

- Microservices and autoscaled systems where instances change constantly.

**Be careful when:**

- Hard-coded IPs.
- A registry that is not highly available, since it becomes a single point of failure.

## 6. Real-world example

When the orders service scales from 3 to 6 instances, checkout finds the new ones automatically.

## 7. AI-era note

Model-serving replicas also come and go with autoscaling, so gateways need to discover healthy ones.

## 8. Common interview questions

**Q: Why not hard-code addresses?**

A: Instances start, stop and move, so addresses change.

**Q: What does a heartbeat do?**

A: It shows an instance is alive, so the registry can drop it when the heartbeats stop.

**Q: Client-side vs server-side discovery?**

A: Client-side: the caller looks up addresses itself. Server-side: a proxy or load balancer does it.

## 9. Links

- [Previous: 37. Batch and stream processing](../../hard/37-batch-stream/README.md)
- [Next: 39. Idempotency](../../hard/39-idempotency/README.md)
- [Back to the index](../../README.md#the-50-concepts)
