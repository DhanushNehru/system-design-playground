<div align="center">

# 🧭 System Design Playground

**Learn system design the easy way: 50 concepts in plain English, with diagrams, interview questions and runnable demos.**

<br>

[![Stars](https://img.shields.io/github/stars/DhanushNehru/system-design-playground?style=for-the-badge&logo=github&color=f5b301)](https://github.com/DhanushNehru/system-design-playground/stargazers)
[![Forks](https://img.shields.io/github/forks/DhanushNehru/system-design-playground?style=for-the-badge&logo=github&color=8250df)](https://github.com/DhanushNehru/system-design-playground/network/members)
[![Issues](https://img.shields.io/github/issues/DhanushNehru/system-design-playground?style=for-the-badge&color=e5534b)](https://github.com/DhanushNehru/system-design-playground/issues)
[![License](https://img.shields.io/github/license/DhanushNehru/system-design-playground?style=for-the-badge&color=2da44e)](LICENSE)

[![Tests](https://img.shields.io/github/actions/workflow/status/DhanushNehru/system-design-playground/tests.yml?branch=main&label=tests&logo=githubactions&logoColor=white)](https://github.com/DhanushNehru/system-design-playground/actions/workflows/tests.yml)
[![Last commit](https://img.shields.io/github/last-commit/DhanushNehru/system-design-playground?color=0969da)](https://github.com/DhanushNehru/system-design-playground/commits/main)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776ab?logo=python&logoColor=white)](#run-the-demos)
[![Concepts](https://img.shields.io/badge/concepts-50-8250df)](#the-50-concepts)
[![Demos](https://img.shields.io/badge/runnable%20demos-22-2da44e)](#run-the-demos)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-ff69b4)](CONTRIBUTING.md)

[**Website**](https://dhanushnehru.github.io/system-design-playground/) · [Start with concept 1](easy/01-client-server/README.md) · [Capstone](capstone/ai-chat-app/README.md) · [Glossary](GLOSSARY.md) · [Report an issue](../../issues/new/choose) · [Contribute](CONTRIBUTING.md)

<br>

<table>
  <tr>
    <td><img src="docs/assets/1-site-home.png" alt="Concept index" width="420"></td>
    <td><img src="docs/assets/2-site-concept.png" alt="A concept page with a diagram" width="420"></td>
  </tr>
</table>

<br>

<!-- **[▶ Watch the full video on YouTube](https://youtu.be/a0uk-OWLVQU)** -->
<a href="https://youtu.be/a0uk-OWLVQU"><img src="docs/assets/1-watch-video-banner.png" alt="Watch the 50 System Design Concepts video on YouTube" width="700"></a>

</div>

---

## Overview

System Design Playground is a free, open source course on system design. It is the companion to the video **"50 System Design Concepts Every Engineer Must Know (AI Era)"**, and the concept numbers match the video.

Look up unfamiliar terms in the [system design glossary](GLOSSARY.md).

Every concept follows the same nine-part page, so you always know where to look:

1. One-line definition
2. Everyday analogy
3. Diagram (Mermaid, rendered by GitHub)
4. How it works
5. Trade-offs
6. Real-world example
7. AI-era note
8. Three interview questions with short answers
9. Links to the previous and next concept

Where a small demo helps, the concept folder also has a `demo.py` that prints a before/after result, plus its unit tests.

## Highlights

| Highlight | Details |
|---|---|
| **50 concepts** | Easy (1-10), Medium (11-30) and Hard (31-50), from client and server to consensus, RAG and AI agents. |
| **22 runnable demos** | Pure Python standard library. No network, no API keys, no dependencies. |
| **Interview practice** | Three questions per concept, with short answers. |
| **Capstone** | [Design an AI chat app](capstone/ai-chat-app/README.md) using 17 of the concepts. |
| **Tested** | Every demo has unit tests that run in CI on each push. |

## Quick start

Clone the repo and read in order:

```bash
git clone https://github.com/DhanushNehru/system-design-playground.git
cd system-design-playground
```

New here? Start with [easy/01-client-server](easy/01-client-server/README.md) and follow the "Next" link at the bottom of each page. When you finish Easy and Medium, try the [capstone](capstone/ai-chat-app/README.md).

## Run the demos

Requirements: Python 3.10 or newer. No other dependencies.

```bash
cd medium/16-caching
python demo.py                  # prints a before/after
python -m unittest test_demo    # runs that demo's tests
```

Example output from the caching demo:

```text
Without cache: 500 ms
With cache   : 157 ms
Speed-up     : 3.2x
```

Run every demo's tests from the repo root:

```bash
python scripts/run_all_tests.py
```

## The 50 concepts

<details open>
<summary><b>Easy (1-10)</b></summary>

| # | Concept | Demo |
|---|---------|------|
| 1 | [Client and server](easy/01-client-server/README.md) | |
| 2 | [DNS](easy/02-dns/README.md) | |
| 3 | [TCP and UDP](easy/03-tcp-udp/README.md) | |
| 4 | [HTTP and HTTPS](easy/04-http-https/README.md) | |
| 5 | [APIs](easy/05-apis/README.md) | |
| 6 | [API styles (REST, GraphQL, gRPC)](easy/06-api-styles/README.md) | |
| 7 | [Real-time connections (WebSockets)](easy/07-websockets/README.md) | |
| 8 | [Latency and throughput](easy/08-latency-throughput/README.md) | |
| 9 | [Back-of-the-envelope math](easy/09-back-of-envelope/README.md) | ✅ |
| 10 | [Proxies (forward and reverse)](easy/10-proxies/README.md) | |

</details>

<details>
<summary><b>Medium (11-30)</b></summary>

| # | Concept | Demo |
|---|---------|------|
| 11 | [Vertical and horizontal scaling](medium/11-scaling/README.md) | |
| 12 | [Load balancers](medium/12-load-balancers/README.md) | ✅ |
| 13 | [Load balancing algorithms](medium/13-load-balancing-algorithms/README.md) | ✅ |
| 14 | [Stateless services](medium/14-stateless-services/README.md) | |
| 15 | [CDN](medium/15-cdn/README.md) | |
| 16 | [Caching](medium/16-caching/README.md) | ✅ |
| 17 | [Cache strategies](medium/17-cache-strategies/README.md) | ✅ |
| 18 | [Cache eviction and TTL](medium/18-cache-eviction-ttl/README.md) | ✅ |
| 19 | [Rate limiting](medium/19-rate-limiting/README.md) | ✅ |
| 20 | [API gateway](medium/20-api-gateway/README.md) | |
| 21 | [Autoscaling](medium/21-autoscaling/README.md) | |
| 22 | [SQL and NoSQL](medium/22-sql-nosql/README.md) | |
| 23 | [ACID](medium/23-acid/README.md) | |
| 24 | [Indexes](medium/24-indexes/README.md) | ✅ |
| 25 | [Replication](medium/25-replication/README.md) | |
| 26 | [Object storage](medium/26-object-storage/README.md) | |
| 27 | [Search indexes (inverted index)](medium/27-search-indexes/README.md) | ✅ |
| 28 | [Monolith and microservices](medium/28-monolith-microservices/README.md) | |
| 29 | [Message queues](medium/29-message-queues/README.md) | ✅ |
| 30 | [Authentication and authorization](medium/30-authn-authz/README.md) | |

</details>

<details>
<summary><b>Hard (31-50)</b></summary>

| # | Concept | Demo |
|---|---------|------|
| 31 | [Sharding](hard/31-sharding/README.md) | ✅ |
| 32 | [Consistent hashing](hard/32-consistent-hashing/README.md) | ✅ |
| 33 | [CAP theorem](hard/33-cap-theorem/README.md) | |
| 34 | [Consistency models](hard/34-consistency-models/README.md) | ✅ |
| 35 | [Denormalization](hard/35-denormalization/README.md) | |
| 36 | [Pub/sub and event-driven design](hard/36-pubsub-event-driven/README.md) | ✅ |
| 37 | [Batch and stream processing](hard/37-batch-stream/README.md) | |
| 38 | [Service discovery](hard/38-service-discovery/README.md) | |
| 39 | [Idempotency](hard/39-idempotency/README.md) | ✅ |
| 40 | [Retries, backoff and circuit breakers](hard/40-retries-circuit-breakers/README.md) | ✅ |
| 41 | [Distributed transactions and sagas](hard/41-sagas/README.md) | ✅ |
| 42 | [Consensus and leader election](hard/42-consensus-leader-election/README.md) | ✅ |
| 43 | [High availability and failover](hard/43-high-availability-failover/README.md) | |
| 44 | [Observability (logs, metrics, traces)](hard/44-observability/README.md) | |
| 45 | [Encryption and secrets](hard/45-encryption-secrets/README.md) | |
| 46 | [Least privilege and defence in depth](hard/46-least-privilege-defence-in-depth/README.md) | |
| 47 | [Embeddings and vector databases](hard/47-embeddings-vector-db/README.md) | ✅ |
| 48 | [RAG (retrieval-augmented generation)](hard/48-rag/README.md) | ✅ |
| 49 | [Serving AI models](hard/49-serving-ai-models/README.md) | ✅ |
| 50 | [AI agents](hard/50-ai-agents/README.md) | ✅ |

</details>

## Capstone

[Design an AI chat app](capstone/ai-chat-app/README.md) is a walkthrough that combines 17 of the concepts above into one architecture, with a Mermaid diagram.

## Repository layout

```text
.
├── easy/                 # Concepts 1-10
├── medium/               # Concepts 11-30
├── hard/                 # Concepts 31-50
├── capstone/ai-chat-app/ # End-to-end design walkthrough
├── scripts/              # Test runner, structure check, website build
├── site/                 # Website configuration
├── docs/assets/          # Images used in this README
├── .github/              # CI workflows, issue forms, templates
├── GLOSSARY.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
└── LICENSE
```

Each concept folder holds a `README.md` and, where there is a demo, `demo.py` and `test_demo.py`.

## Contributing

Contributions are welcome, from typo fixes to new demos.

- Browse the [open issues](../../issues) and pick one labelled `good first issue` or `help wanted`.
- Spot something wrong? Open a [concept fix](../../issues/new/choose).
- Want to add a demo? Use the demo request form. Read [CONTRIBUTING.md](CONTRIBUTING.md) first, and follow the [Code of Conduct](CODE_OF_CONDUCT.md).

If this helps you, please star the repo. It helps other people find it.

## Accuracy

These pages simplify on purpose. Real systems differ in the details, so words like "often" and "usually" appear a lot. If you find a mistake, please open an issue.

## Author

Built by [Dhanush Nehru](https://github.com/DhanushNehru). Follow on [X](https://x.com/Dhanush_Nehru).

## License

Released under the [MIT License](LICENSE).
