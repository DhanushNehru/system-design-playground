# 4. HTTP and HTTPS

*Level: Easy*

## 1. One-line definition

HTTP is the language browsers and servers use to talk on the web. HTTPS is HTTP with encryption.

## 2. Everyday analogy

HTTP is a postcard anyone can read on the way. HTTPS is the same message in a sealed envelope.

## 3. Diagram

```mermaid
sequenceDiagram
    participant B as Browser
    participant S as Server
    B->>S: TLS handshake (agree on encryption)
    S-->>B: Certificate and keys
    B->>S: GET /menu (encrypted)
    S-->>B: 200 OK + data (encrypted)
```

## 4. How it works

1. A request has a method (GET, POST...), a path, headers and sometimes a body.
2. A response has a status code (200 OK, 404 Not Found, 500 Server Error), headers and a body.
3. HTTP is stateless: each request stands alone, so the server does not remember the last one unless you send a cookie or token.
4. HTTPS adds TLS. The server shows a certificate to prove who it is, and both sides agree on keys.
5. After that, anyone watching the network sees only scrambled data.

## 5. Trade-offs

**Use it when:**

- Use HTTPS for essentially everything on the public internet.
- Use the right method and status code so clients can understand results.

**Be careful when:**

- Plain HTTP exposes passwords and data to anyone on the path.
- HTTPS hides the content, not the fact that you talked to a server.

## 6. Real-world example

When you log in to a shopping site, HTTPS stops someone on the café Wi-Fi from reading your password.

## 7. AI-era note

API keys for AI services travel in request headers, so they must only ever be sent over HTTPS.

## 8. Common interview questions

**Q: What is the difference between GET and POST?**

A: GET reads data and should not change anything. POST sends data to create or change something.

**Q: What does HTTPS protect against?**

A: Eavesdropping and tampering on the network, and it helps prove you reached the real server.

**Q: What does stateless mean for HTTP?**

A: Each request carries everything the server needs. The server does not keep memory of earlier requests by itself.

## 9. Links

- [Previous: 3. TCP and UDP](../../easy/03-tcp-udp/README.md)
- [Next: 5. APIs](../../easy/05-apis/README.md)
- [Back to the index](../../README.md#the-50-concepts)
