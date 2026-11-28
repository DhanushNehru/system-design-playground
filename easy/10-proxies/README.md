# 10. Proxies (forward and reverse)

*Level: Easy*

## 1. One-line definition

A proxy is a middleman that passes requests on behalf of someone else.

## 2. Everyday analogy

A forward proxy is a personal assistant who makes calls for you. A reverse proxy is a receptionist who takes calls for the company.

## 3. Diagram

```mermaid
flowchart LR
    subgraph Forward proxy
      U1[Users] --> FP[Proxy] --> Web1[Internet]
    end
    subgraph Reverse proxy
      Web2[Internet] --> RP[Proxy] --> S1[Server 1]
      RP --> S2[Server 2]
    end
```

## 4. How it works

1. A forward proxy sits in front of clients. The outside world sees the proxy, not the clients. Companies use it to filter or log traffic.
2. A reverse proxy sits in front of servers. Clients talk to it and never see the servers behind it.
3. A reverse proxy can handle HTTPS, cache responses, compress data, hide internal servers and spread load.
4. Load balancers and API gateways are often reverse proxies with extra jobs.

## 5. Trade-offs

**Use it when:**

- Forward: control or monitor outgoing traffic.
- Reverse: protect servers, terminate HTTPS, add caching and routing.

**Be careful when:**

- A proxy adds one more hop and one more thing that can fail.
- A badly configured proxy can leak or log sensitive data.

## 6. Real-world example

A website puts a reverse proxy at its front door so users never connect straight to the application servers.

## 7. AI-era note

A reverse proxy in front of model servers can add authentication, rate limits and logging for every AI request.

## 8. Common interview questions

**Q: What is the difference between a forward and a reverse proxy?**

A: A forward proxy represents clients. A reverse proxy represents servers.

**Q: Name two jobs of a reverse proxy.**

A: Terminating HTTPS and spreading traffic across servers. Caching is another.

**Q: Is a load balancer a proxy?**

A: Often yes. Many load balancers are reverse proxies that choose a backend for each request.

## 9. Links

- [Previous: 9. Back-of-the-envelope math](../../easy/09-back-of-envelope/README.md)
- [Next: 11. Vertical and horizontal scaling](../../medium/11-scaling/README.md)
- [Back to the index](../../README.md#the-50-concepts)
