# 28. Monolith and microservices

*Level: Medium*

## 1. One-line definition

A monolith is one deployable application. Microservices split the system into small services that run and deploy separately.

## 2. Everyday analogy

A monolith is one big restaurant kitchen. Microservices are separate food stalls, each with its own staff, working together.

## 3. Diagram

```mermaid
flowchart LR
    subgraph Monolith
      M[One app: users + orders + payments]
    end
    subgraph Microservices
      U[Users] --- O[Orders] --- P[Payments]
    end
```

## 4. How it works

1. A monolith is simple to build, test and deploy at first, and calls inside it are fast.
2. As teams and code grow, it can get hard to change without breaking something.
3. Microservices split by business area. Teams can deploy and scale each service on its own.
4. The cost: network calls can fail or be slow, data is spread over many stores, and you need good monitoring.
5. A well-structured monolith (a modular monolith) is a strong middle path.
6. Many teams start with a monolith and split out parts only when there is a clear reason.

## 5. Trade-offs

**Use it when:**

- Monolith: small teams, new products.
- Microservices: large teams, parts with very different scaling needs.

**Be careful when:**

- Splitting too early. You pay the complexity before you get the benefits.
- Services that share one database, which brings back tight coupling.

## 6. Real-world example

A delivery startup runs one app, and later moves payments into its own service because it needs stricter security.

## 7. AI-era note

A model-serving component is often split out as its own service, because it needs different hardware and scaling.

## 8. Common interview questions

**Q: What is one benefit of a monolith?**

A: It is simpler to build, test and run, especially for small teams.

**Q: What is a cost of microservices?**

A: More moving parts: network failures, distributed data and harder debugging.

**Q: When would you split a service out?**

A: When it needs to scale, deploy or be owned separately from the rest.

## 9. Links

- [Previous: 27. Search indexes (inverted index)](../../medium/27-search-indexes/README.md)
- [Next: 29. Message queues](../../medium/29-message-queues/README.md)
- [Back to the index](../../README.md#the-50-concepts)
