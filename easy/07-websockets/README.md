# 7. Real-time connections (WebSockets)

*Level: Easy*

## 1. One-line definition

A WebSocket is a long-lived connection where the client and server can send messages to each other at any time.

## 2. Everyday analogy

Normal HTTP is sending letters back and forth. A WebSocket is a phone call that stays open.

## 3. Diagram

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: HTTP upgrade request
    S-->>C: Connection upgraded
    S-->>C: New message!
    C->>S: Typing...
    S-->>C: Another message
```

## 4. How it works

1. The client starts with a normal HTTP request asking to upgrade.
2. If the server agrees, the same connection stays open.
3. Either side can now send small messages without a new request each time.
4. The server must keep track of every open connection, which uses memory.
5. Connections can drop, so clients usually reconnect and ask for anything they missed.

## 5. Trade-offs

**Use it when:**

- Chat, live scores, collaborative editing, multiplayer games, live dashboards.
- Simpler alternatives exist: polling, or Server-Sent Events when only the server pushes.

**Be careful when:**

- Many open connections are costly to scale and balance.
- If updates are rare, simple polling is often easier.

## 6. Real-world example

In a messaging app, a new message appears instantly because the server pushes it down your open connection.

## 7. AI-era note

Chat assistants often stream the reply word by word. This can use WebSockets, or Server-Sent Events, which is simpler for one-way streaming.

## 8. Common interview questions

**Q: How is a WebSocket different from polling?**

A: Polling asks again and again. A WebSocket keeps one connection open so the server can push at once.

**Q: What is a downside of WebSockets at scale?**

A: Each connection holds server resources, and load balancing and reconnecting get more complex.

**Q: When are Server-Sent Events enough?**

A: When only the server needs to push updates, like notifications or streamed text.

## 9. Links

- [Previous: 6. API styles (REST, GraphQL, gRPC)](../../easy/06-api-styles/README.md)
- [Next: 8. Latency and throughput](../../easy/08-latency-throughput/README.md)
- [Back to the index](../../README.md#the-50-concepts)
