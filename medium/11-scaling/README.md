# 11. Vertical and horizontal scaling

*Level: Medium*

## 1. One-line definition

Vertical scaling makes one machine bigger. Horizontal scaling adds more machines.

## 2. Everyday analogy

Vertical: hire one stronger cashier. Horizontal: open more checkout lanes.

## 3. Diagram

```mermaid
flowchart LR
    subgraph Vertical
      A[Small server] --> B[Bigger server]
    end
    subgraph Horizontal
      C[Server] --- D[Server] --- E[Server]
    end
```

## 4. How it works

1. Vertical scaling: add CPU, memory or disk to the same machine. It is simple, and your code does not change.
2. It has a ceiling: machines only get so big, and bigger ones cost disproportionately more.
3. Horizontal scaling: run many copies and share the work, usually behind a load balancer.
4. It can grow much further and survive a machine failing, but the app must work across many machines (see stateless services).
5. Many teams start vertical for simplicity and go horizontal when they need to.

## 5. Trade-offs

**Use it when:**

- Vertical: early stage, databases that are hard to split, quick relief.
- Horizontal: web and API servers, high traffic, high availability.

**Be careful when:**

- Vertical alone leaves one machine as a single point of failure.
- Horizontal adds complexity: coordination, deployment and data consistency.

## 6. Real-world example

A delivery app starts on one server, upgrades it once, then adds more servers before the dinner rush.

## 7. AI-era note

GPU servers are expensive and scarce, so AI systems often scale horizontally with a queue in front, and carefully choose the GPU size.

## 8. Common interview questions

**Q: What is the main limit of vertical scaling?**

A: A single machine can only grow so far, and it remains a single point of failure.

**Q: What does an app need to scale horizontally?**

A: Usually stateless servers, so any copy can handle any request.

**Q: Which is better?**

A: Neither always. Start simple, and scale out when limits or availability needs demand it.

## 9. Links

- [Previous: 10. Proxies (forward and reverse)](../../easy/10-proxies/README.md)
- [Next: 12. Load balancers](../../medium/12-load-balancers/README.md)
- [Back to the index](../../README.md#the-50-concepts)
