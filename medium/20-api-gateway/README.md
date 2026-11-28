# 20. API gateway

*Level: Medium*

## 1. One-line definition

An API gateway is a single front door that sits in front of your services and handles common jobs.

## 2. Everyday analogy

A hotel reception desk: guests check in once, and reception sends them to the right department.

## 3. Diagram

```mermaid
flowchart LR
    C[Clients] --> G[API gateway]
    G --> U[Users service]
    G --> O[Orders service]
    G --> P[Payments service]
```

## 4. How it works

1. All client requests enter through the gateway.
2. It checks authentication, applies rate limits and validates requests.
3. It routes each request to the right service, for example /orders goes to the orders service.
4. It can also log, collect metrics, cache responses and combine results.
5. Services behind it can stay simpler, because common rules live in one place.

## 5. Trade-offs

**Use it when:**

- Microservices with many public endpoints.
- When you want consistent security and limits.

**Be careful when:**

- It is one more hop, and it can become a bottleneck or single point of failure if not made redundant.
- Putting too much business logic in the gateway makes it hard to manage.

## 6. Real-world example

A delivery app has one public address. The gateway sends map calls, order calls and payment calls to separate services.

## 7. AI-era note

An AI gateway can add keys, logging, spending limits and model routing in one place.

## 8. Common interview questions

**Q: What is the difference between an API gateway and a load balancer?**

A: A load balancer spreads traffic across copies of a service. A gateway also handles authentication, routing and policies across different services.

**Q: What jobs does a gateway do?**

A: Authentication, rate limiting, routing, logging and sometimes caching.

**Q: What is a risk?**

A: It can become a bottleneck or single point of failure, so run it redundantly.

## 9. Links

- [Previous: 19. Rate limiting](../../medium/19-rate-limiting/README.md)
- [Next: 21. Autoscaling](../../medium/21-autoscaling/README.md)
- [Back to the index](../../README.md#the-50-concepts)
