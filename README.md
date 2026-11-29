# System Design Playground

Learn system design the easy way: 50 concepts explained in plain English, with diagrams, interview questions and small runnable demos.

**Read it as a website: [dhanushnehru.github.io/system-design-playground](https://dhanushnehru.github.io/system-design-playground/)** - same content, with search, progress tracking and tap-to-reveal interview answers.

This repo is the companion to the video **"50 System Design Concepts Every Engineer Must Know (AI Era)"**. The numbers below match the video.

**New here? Start with [easy/01-client-server](easy/01-client-server/README.md)** and follow the "Next" link at the bottom of each page.

Look up unfamiliar terms in the [system design glossary](GLOSSARY.md).

## How to use this repo

1. Watch the video, or just read. Each concept has its own folder with a `README.md`.
2. Every concept page has the same nine parts: a one-line definition, an everyday analogy, a diagram, how it works, trade-offs, a real-world example, an AI-era note, three interview questions with short answers, and links to the previous and next concept.
3. Where a small demo helps, the folder also has `demo.py` and `test_demo.py`.
4. When you are done with Easy and Medium, try the [capstone](capstone/ai-chat-app/README.md), which combines 17 concepts into one AI chat app design.

Diagrams use [Mermaid](https://mermaid.js.org/), which GitHub shows automatically.

## The 50 concepts

| # | Concept | Level | Demo |
|---|---------|-------|------|
| 1 | [Client and server](easy/01-client-server/README.md) | Easy | No |
| 2 | [DNS](easy/02-dns/README.md) | Easy | No |
| 3 | [TCP and UDP](easy/03-tcp-udp/README.md) | Easy | No |
| 4 | [HTTP and HTTPS](easy/04-http-https/README.md) | Easy | No |
| 5 | [APIs](easy/05-apis/README.md) | Easy | No |
| 6 | [API styles (REST, GraphQL, gRPC)](easy/06-api-styles/README.md) | Easy | No |
| 7 | [Real-time connections (WebSockets)](easy/07-websockets/README.md) | Easy | No |
| 8 | [Latency and throughput](easy/08-latency-throughput/README.md) | Easy | No |
| 9 | [Back-of-the-envelope math](easy/09-back-of-envelope/README.md) | Easy | Yes |
| 10 | [Proxies (forward and reverse)](easy/10-proxies/README.md) | Easy | No |
| 11 | [Vertical and horizontal scaling](medium/11-scaling/README.md) | Medium | No |
| 12 | [Load balancers](medium/12-load-balancers/README.md) | Medium | Yes |
| 13 | [Load balancing algorithms](medium/13-load-balancing-algorithms/README.md) | Medium | Yes |
| 14 | [Stateless services](medium/14-stateless-services/README.md) | Medium | No |
| 15 | [CDN](medium/15-cdn/README.md) | Medium | No |
| 16 | [Caching](medium/16-caching/README.md) | Medium | Yes |
| 17 | [Cache strategies](medium/17-cache-strategies/README.md) | Medium | Yes |
| 18 | [Cache eviction and TTL](medium/18-cache-eviction-ttl/README.md) | Medium | Yes |
| 19 | [Rate limiting](medium/19-rate-limiting/README.md) | Medium | Yes |
| 20 | [API gateway](medium/20-api-gateway/README.md) | Medium | No |
| 21 | [Autoscaling](medium/21-autoscaling/README.md) | Medium | No |
| 22 | [SQL and NoSQL](medium/22-sql-nosql/README.md) | Medium | No |
| 23 | [ACID](medium/23-acid/README.md) | Medium | No |
| 24 | [Indexes](medium/24-indexes/README.md) | Medium | Yes |
| 25 | [Replication](medium/25-replication/README.md) | Medium | No |
| 26 | [Object storage](medium/26-object-storage/README.md) | Medium | No |
| 27 | [Search indexes (inverted index)](medium/27-search-indexes/README.md) | Medium | Yes |
| 28 | [Monolith and microservices](medium/28-monolith-microservices/README.md) | Medium | No |
| 29 | [Message queues](medium/29-message-queues/README.md) | Medium | Yes |
| 30 | [Authentication and authorization](medium/30-authn-authz/README.md) | Medium | No |
| 31 | [Sharding](hard/31-sharding/README.md) | Hard | Yes |
| 32 | [Consistent hashing](hard/32-consistent-hashing/README.md) | Hard | Yes |
| 33 | [CAP theorem](hard/33-cap-theorem/README.md) | Hard | No |
| 34 | [Consistency models](hard/34-consistency-models/README.md) | Hard | Yes |
| 35 | [Denormalization](hard/35-denormalization/README.md) | Hard | No |
| 36 | [Pub/sub and event-driven design](hard/36-pubsub-event-driven/README.md) | Hard | Yes |
| 37 | [Batch and stream processing](hard/37-batch-stream/README.md) | Hard | No |
| 38 | [Service discovery](hard/38-service-discovery/README.md) | Hard | No |
| 39 | [Idempotency](hard/39-idempotency/README.md) | Hard | Yes |
| 40 | [Retries, backoff and circuit breakers](hard/40-retries-circuit-breakers/README.md) | Hard | Yes |
| 41 | [Distributed transactions and sagas](hard/41-sagas/README.md) | Hard | Yes |
| 42 | [Consensus and leader election](hard/42-consensus-leader-election/README.md) | Hard | Yes |
| 43 | [High availability and failover](hard/43-high-availability-failover/README.md) | Hard | No |
| 44 | [Observability (logs, metrics, traces)](hard/44-observability/README.md) | Hard | No |
| 45 | [Encryption and secrets](hard/45-encryption-secrets/README.md) | Hard | No |
| 46 | [Least privilege and defence in depth](hard/46-least-privilege-defence-in-depth/README.md) | Hard | No |
| 47 | [Embeddings and vector databases](hard/47-embeddings-vector-db/README.md) | Hard | Yes |
| 48 | [RAG (retrieval-augmented generation)](hard/48-rag/README.md) | Hard | Yes |
| 49 | [Serving AI models](hard/49-serving-ai-models/README.md) | Hard | Yes |
| 50 | [AI agents](hard/50-ai-agents/README.md) | Hard | Yes |

## Capstone

[Design an AI chat app](capstone/ai-chat-app/README.md): a walkthrough that uses 17 of the concepts above, with a Mermaid architecture diagram.

## How to run the demos

You need Python 3.10 or newer. The demos use only the standard library, need no network and no API keys.

```bash
cd medium/19-rate-limiting
python demo.py                  # prints a before/after
python -m unittest test_demo    # runs that demo's tests
```

To run every demo's tests at once from the repo root:

```bash
python scripts/run_all_tests.py
```

The same script runs on every push through GitHub Actions.

## Contributing

Fixes and new ideas are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) to see how to fix a concept or add a demo, and check the [open issues](../../issues) for good first issues.

## Accuracy

These pages simplify on purpose. Real systems differ in the details, so words like "often" and "usually" appear a lot. If you spot something wrong or unclear, please open an issue.

## License

[MIT](LICENSE) © Dhanush Nehru
