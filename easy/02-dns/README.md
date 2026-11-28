# 2. DNS

*Level: Easy*

## 1. One-line definition

DNS (Domain Name System) turns a name like example.com into an IP address that computers use.

## 2. Everyday analogy

A phone book: you look up a name and get a number.

## 3. Diagram

```mermaid
sequenceDiagram
    participant B as Browser
    participant R as DNS resolver
    participant D as DNS servers
    B->>R: Where is example.com?
    R->>D: Ask (if not cached)
    D-->>R: 93.184.216.34
    R-->>B: 93.184.216.34
```

## 4. How it works

1. You type a name into the browser.
2. The browser and operating system check their own caches first.
3. If nothing is cached, a DNS resolver (often run by your internet provider or a public service) looks the name up.
4. The resolver asks a chain of DNS servers until one knows the answer.
5. The answer comes back with a TTL, which says how long it may be cached.
6. The browser then connects to the IP address.

## 5. Trade-offs

**Use it when:**

- Lets people use names instead of numbers.
- Lets you move a service to a new IP without telling users.

**Be careful when:**

- Changes are not instant everywhere, because caches keep old answers until the TTL runs out.
- DNS is a dependency: if it fails, users often cannot reach you even if your servers are fine.

## 6. Real-world example

When a food delivery app moves to new servers, it updates its DNS record, and users slowly start reaching the new address.

## 7. AI-era note

AI APIs are reached by name too. If you pin an IP address in your code, you may break when the provider moves.

## 8. Common interview questions

**Q: What does a DNS TTL do?**

A: It tells caches how long they may keep an answer before asking again. A short TTL means changes spread faster, but there are more lookups.

**Q: Why can a DNS change take a while to show up?**

A: Many resolvers and browsers cache the old answer until its TTL expires.

**Q: Can DNS be used for load balancing?**

A: Yes. A name can return several IPs, or different IPs for different regions. It is coarse, because caches ignore server health.

## 9. Links

- [Previous: 1. Client and server](../../easy/01-client-server/README.md)
- [Next: 3. TCP and UDP](../../easy/03-tcp-udp/README.md)
- [Back to the index](../../README.md#the-50-concepts)
