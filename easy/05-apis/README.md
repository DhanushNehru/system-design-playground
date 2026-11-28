# 5. APIs

*Level: Easy*

## 1. One-line definition

An API (application programming interface) is a set of rules that lets one program ask another program to do something.

## 2. Everyday analogy

A restaurant menu: you pick from what is offered and do not need to know how the kitchen works.

## 3. Diagram

```mermaid
flowchart LR
    App[Mobile app] -->|"GET /orders/42"| API[Orders API]
    API --> DB[(Database)]
    API -->|JSON| App
```

## 4. How it works

1. The API owner decides what you can ask for and in what format.
2. A client sends a request such as GET /orders/42.
3. The server checks who you are, checks the input, does the work and returns data, often as JSON.
4. A good API stays stable. Changes that break old clients go in a new version.
5. Good APIs also give clear errors and documentation.

## 5. Trade-offs

**Use it when:**

- When different programs, teams or companies must work together.
- To hide internal details so they can change freely.

**Be careful when:**

- Every public API is a promise you must keep supporting.
- Skipping input checks and authentication leaves it open to abuse.

## 6. Real-world example

A delivery app asks a maps API for the driver's route instead of building its own maps.

## 7. AI-era note

Large language models are mostly used through APIs: you send a prompt, and you get text back.

## 8. Common interview questions

**Q: What makes an API good?**

A: It is consistent, documented, stable, secure and gives clear errors.

**Q: Why version an API?**

A: So you can improve it without breaking apps that still use the old behaviour.

**Q: What is an API key for?**

A: It identifies the caller so you can control access and apply limits. It is not a replacement for real user authentication.

## 9. Links

- [Previous: 4. HTTP and HTTPS](../../easy/04-http-https/README.md)
- [Next: 6. API styles (REST, GraphQL, gRPC)](../../easy/06-api-styles/README.md)
- [Back to the index](../../README.md#the-50-concepts)
