# 13. Load balancing algorithms

*Level: Medium*

## 1. One-line definition

The rule a load balancer uses to pick which server gets the next request.

## 2. Everyday analogy

Choosing a supermarket queue: take turns, pick the shortest line, or always send a given customer to the same till.

## 3. Diagram

```mermaid
flowchart TB
    R[Request] --> A{Algorithm}
    A -->|Round robin| S1[Next server in order]
    A -->|Least connections| S2[Least busy server]
    A -->|Hash| S3[Same server for the same key]
```

## 4. How it works

1. Round robin: servers take turns. Simple and fair when requests cost the same.
2. Weighted round robin: stronger servers get a bigger share.
3. Least connections: send to the server with the fewest open connections. Better when requests vary a lot.
4. Hashing (for example by user or IP): the same key goes to the same server, which helps with caches and sticky sessions.
5. The demo in this folder shows round robin, least connections and hashing side by side.

## 5. Trade-offs

**Use it when:**

- Round robin by default.
- Least connections for long or uneven requests.
- Hashing when a server keeps useful local state for a user.

**Be careful when:**

- Round robin ignores how busy servers are.
- Hashing can pile load on one server if some keys are very popular, and moving servers reshuffles keys (see consistent hashing).

## 6. Real-world example

A video site uses least connections, because some viewers stream for hours and others for seconds.

## 7. AI-era note

Prompts and replies vary hugely in length, so least-loaded routing usually beats strict round robin for AI model servers.

## 8. Common interview questions

**Q: When is round robin a poor choice?**

A: When requests differ a lot in cost, so some servers get overloaded.

**Q: Why use hashing?**

A: So the same user or key reaches the same server, which keeps local caches warm.

**Q: What is a weighted algorithm?**

A: One that gives bigger servers a larger share of requests.

## Try the demo

From this folder (Python 3.10 or newer, standard library only):

```bash
python demo.py          # prints a clear before/after
python -m unittest test_demo   # run the tests
```

## 9. Links

- [Previous: 12. Load balancers](../../medium/12-load-balancers/README.md)
- [Next: 14. Stateless services](../../medium/14-stateless-services/README.md)
- [Back to the index](../../README.md#the-50-concepts)
