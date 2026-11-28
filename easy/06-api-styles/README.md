# 6. API styles (REST, GraphQL, gRPC)

*Level: Easy*

## 1. One-line definition

REST, GraphQL and gRPC are three common ways to design an API.

## 2. Everyday analogy

REST is ordering from a fixed menu. GraphQL is building your own plate and taking only what you want. gRPC is a fast private phone line between kitchens.

## 3. Diagram

```mermaid
flowchart TB
    subgraph REST
      R1[GET /users/1] --> R2[Whole user object]
    end
    subgraph GraphQL
      G1["query { user(id:1) { name } }"] --> G2[Only the name]
    end
    subgraph gRPC
      P1["GetUser(1)"] --> P2[Compact binary reply]
    end
```

## 4. How it works

1. REST uses URLs for things (/users/1) and HTTP methods for actions. It is simple and works everywhere.
2. GraphQL has one endpoint. The client writes a query that lists exactly the fields it wants.
3. gRPC defines calls in a schema file and sends compact binary data, often between internal services.
4. Pick by who calls the API and what they need.

## 5. Trade-offs

**Use it when:**

- REST: public APIs and most apps.
- GraphQL: many different clients that each need different fields.
- gRPC: fast service-to-service calls and streaming.

**Be careful when:**

- REST can return too much or too little data, so clients may need several calls.
- GraphQL needs extra care for caching and expensive queries.
- gRPC is harder to call straight from a browser and harder to debug by hand.

## 6. Real-world example

A delivery app uses REST for its public API, and gRPC between the order and payment services.

## 7. AI-era note

Many AI APIs are REST-style over HTTP, and often stream results back as they are generated.

## 8. Common interview questions

**Q: When would GraphQL be a good fit?**

A: When many clients need different slices of the same data and you want fewer round trips.

**Q: Why is gRPC often used between internal services?**

A: It is compact and fast, and the schema keeps both sides in agreement.

**Q: Is REST outdated?**

A: No. It is simple, well understood and still the usual default.

## 9. Links

- [Previous: 5. APIs](../../easy/05-apis/README.md)
- [Next: 7. Real-time connections (WebSockets)](../../easy/07-websockets/README.md)
- [Back to the index](../../README.md#the-50-concepts)
