# 1. Client and server

*Level: Easy*

## 1. One-line definition

A client asks for something, and a server answers.

## 2. Everyday analogy

You are a customer at a restaurant (the client). The kitchen (the server) makes your food when you order.

## 3. Diagram

```mermaid
sequenceDiagram
    participant C as Client (your phone)
    participant S as Server
    C->>S: Request: show my profile
    S-->>C: Response: profile data
```

## 4. How it works

1. A client is any program that starts a request: a browser, a phone app, or another server.
2. A server is a program that waits for requests and sends back responses.
3. The client finds the server by an address (see DNS) and sends the request over the network.
4. The server does the work, often reading from a database, and replies.
5. One server usually handles many clients at once.

## 5. Trade-offs

**Use it when:**

- Almost every web and mobile app uses this model.
- Keeps the logic and data in one trusted place.

**Be careful when:**

- A single server is a single point of failure. If it stops, every client is affected.
- Work that must run with no network at all needs logic on the device too.

## 6. Real-world example

A food delivery app on your phone asks a server for the list of nearby restaurants.

## 7. AI-era note

A chat assistant follows the same pattern: your app is the client, and a model server generates the reply.

## 8. Common interview questions

**Q: What is the difference between a client and a server?**

A: A client starts requests. A server waits for requests and answers them. One program can be both, depending on the moment.

**Q: Can a server be a client?**

A: Yes. A web server often acts as a client when it calls a database or another service.

**Q: Why not put everything in the client?**

A: Secrets, shared data and rules the user must not change belong on a server you control.

## 9. Links

- [Next: 2. DNS](../../easy/02-dns/README.md)
- [Back to the index](../../README.md#the-50-concepts)
