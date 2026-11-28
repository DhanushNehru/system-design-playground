# 12. Load balancers

*Level: Medium*

## 1. One-line definition

A load balancer spreads incoming requests across several servers.

## 2. Everyday analogy

The door person at a busy venue who sends each guest to the table with space.

## 3. Diagram

```mermaid
flowchart LR
    U[Users] --> LB{Load balancer}
    LB --> S1[Server 1]
    LB --> S2[Server 2]
    LB --> S3[Server 3]
```

## 4. How it works

1. Users connect to one address, which belongs to the load balancer.
2. The load balancer picks a server using an algorithm (see the next concept).
3. It runs health checks, and stops sending traffic to servers that fail.
4. Some work at the connection level (layer 4), others understand HTTP (layer 7) and can route by path or header.
5. The load balancer itself must not be a single point of failure, so it is usually run in pairs or as a managed service.

## 5. Trade-offs

**Use it when:**

- Any service with more than one server.
- To deploy without downtime: move traffic away from servers being updated.

**Be careful when:**

- A single load balancer can become a bottleneck or a point of failure.
- Without health checks, it keeps sending users to dead servers.

## 6. Real-world example

A ticket site spreads buyers across many servers when sales open.

## 7. AI-era note

Model servers differ a lot in load per request, so AI traffic often needs smarter balancing than simple turns.

## 8. Common interview questions

**Q: What does a health check do?**

A: It tests servers regularly so the balancer can skip broken ones.

**Q: What is the difference between layer 4 and layer 7 balancing?**

A: Layer 4 forwards connections without reading the content. Layer 7 reads HTTP and can route by URL or headers.

**Q: Can a load balancer fail?**

A: Yes. That is why you run more than one or use a managed, redundant service.

## Try the demo

From this folder (Python 3.10 or newer, standard library only):

```bash
python demo.py          # prints a clear before/after
python -m unittest test_demo   # run the tests
```

## 9. Links

- [Previous: 11. Vertical and horizontal scaling](../../medium/11-scaling/README.md)
- [Next: 13. Load balancing algorithms](../../medium/13-load-balancing-algorithms/README.md)
- [Back to the index](../../README.md#the-50-concepts)
