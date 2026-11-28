# 14. Stateless services

*Level: Medium*

## 1. One-line definition

A stateless service keeps no user-specific memory between requests, so any copy can handle any request.

## 2. Everyday analogy

A help desk where every agent can read your full case file, instead of one agent who must remember you.

## 3. Diagram

```mermaid
flowchart LR
    U[User] --> LB{Load balancer}
    LB --> A[Server A]
    LB --> B[Server B]
    A --> S[(Shared session store)]
    B --> S
```

## 4. How it works

1. Each request carries what the server needs, such as a token, or the server reads it from a shared store.
2. Session data lives outside the server, for example in a database or a cache.
3. Because servers hold no unique data, you can add, remove or restart them freely.
4. This is what makes horizontal scaling and autoscaling practical.
5. Anything that must be remembered goes to a shared place, like a database.

## 5. Trade-offs

**Use it when:**

- Web and API servers that must scale out.
- Anywhere you want easy restarts and rolling deployments.

**Be careful when:**

- Truly stateful needs (like a game server or a database) cannot be fully stateless.
- A shared session store adds a network call and becomes something to keep healthy.

## 6. Real-world example

You can log in on one server and your next request lands on another without being logged out.

## 7. AI-era note

Keep model servers stateless where you can. Store conversation history in a database and send the needed history with each request.

## 8. Common interview questions

**Q: Why are stateless services easier to scale?**

A: Any instance can serve any request, so you can simply add more.

**Q: Where does the state go?**

A: Into shared storage such as a database or cache, or into the request itself, such as a signed token.

**Q: Is it a problem to use sticky sessions?**

A: It works, but it limits balancing and makes failures more painful, so stateless is usually preferred.

## 9. Links

- [Previous: 13. Load balancing algorithms](../../medium/13-load-balancing-algorithms/README.md)
- [Next: 15. CDN](../../medium/15-cdn/README.md)
- [Back to the index](../../README.md#the-50-concepts)
