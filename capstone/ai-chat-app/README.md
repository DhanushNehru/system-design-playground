# Capstone: design an AI chat app

You have seen the concepts one by one. Now let us combine **17 of them** into one design: a chat app where users talk to an AI assistant and can ask questions about their own documents.

## Requirements

- Users sign in and chat. Replies appear word by word.
- The assistant can use the user's uploaded documents to answer (RAG).
- Millions of users in total, with busy and quiet hours.
- Keep costs and delays under control, and keep each user's data private.

## Architecture

```mermaid
flowchart TB
    U[User app: web or mobile] -->|HTTPS| GW[API gateway: auth, token rate limits, routing]
    GW --> LB{Load balancer}
    LB --> C1[Chat server 1]
    LB --> C2[Chat server 2]
    LB --> C3[Chat server N]
    C1 & C2 & C3 --> CACHE[(Cache: sessions, answers)]
    C1 & C2 & C3 --> DB[(SQL primary: users, chats)]
    DB -. replication .-> RDB[(SQL replicas)]
    C1 & C2 & C3 --> RAG[Retrieval service]
    RAG --> VDB[(Vector database)]
    C1 & C2 & C3 --> MQ[[Message queue]]
    MQ --> W[Workers: summaries, document embedding]
    W --> VDB
    C1 & C2 & C3 --> MS[Model service: batching, token limits]
    MS -->|stream tokens| C1
    C1 -->|WebSocket or SSE| U
    OBS[Logs, metrics, traces] -. collects from all .- GW
    AS[Autoscaler] -. watches CPU, queue length .- LB
```

## Which concepts are used and why

| Concept | Role in this design |
|---------|---------------------|
| [1. Client and server](../../easy/01-client-server/README.md) | The phone or web app is the client. The chat backend is the server. |
| [4. HTTP and HTTPS](../../easy/04-http-https/README.md) | All traffic uses HTTPS, so prompts and replies are encrypted on the way. |
| [7. Real-time connections (WebSockets)](../../easy/07-websockets/README.md) | Replies stream to the user over a WebSocket (or Server-Sent Events), so text appears as it is written. |
| [12. Load balancers](../../medium/12-load-balancers/README.md) | A load balancer spreads users across several chat servers and skips unhealthy ones. |
| [14. Stateless services](../../medium/14-stateless-services/README.md) | Chat servers are stateless. Conversation history lives in a database, so any server can serve any user. |
| [16. Caching](../../medium/16-caching/README.md) | A cache holds repeated work such as common answers and recent conversation state. |
| [19. Rate limiting](../../medium/19-rate-limiting/README.md) | Rate limiting counts tokens per user, so one person cannot use all the model capacity. |
| [20. API gateway](../../medium/20-api-gateway/README.md) | An API gateway is the front door: authentication, limits, routing and logging. |
| [21. Autoscaling](../../medium/21-autoscaling/README.md) | Autoscaling adds chat servers and model workers when traffic or queue length grows. |
| [22. SQL and NoSQL](../../medium/22-sql-nosql/README.md) | SQL stores users, plans and conversations. A key-value store can hold sessions and counters. |
| [25. Replication](../../medium/25-replication/README.md) | The database has replicas, so reads scale and a failed primary can be replaced. |
| [29. Message queues](../../medium/29-message-queues/README.md) | Slow jobs such as summaries and file processing go through a message queue to workers. |
| [30. Authentication and authorization](../../medium/30-authn-authz/README.md) | Users log in (authentication), and every request is checked against what they may do (authorization). |
| [44. Observability (logs, metrics, traces)](../../hard/44-observability/README.md) | Logs, metrics and traces show errors, time to first token, token use and cost. |
| [47. Embeddings and vector databases](../../hard/47-embeddings-vector-db/README.md) | Documents and notes are turned into embeddings and stored in a vector database. |
| [48. RAG (retrieval-augmented generation)](../../hard/48-rag/README.md) | RAG retrieves the user's own documents and passes them to the model with the question. |
| [49. Serving AI models](../../hard/49-serving-ai-models/README.md) | The model service batches requests, streams tokens, enforces token limits and can return cached answers. |

## A request, step by step

1. The user types a question. The app sends it over HTTPS to the API gateway.
2. The gateway checks the login token (authentication), checks that the user may use chat (authorization), and checks the token budget (rate limiting).
3. The load balancer picks a healthy, stateless chat server.
4. The chat server loads the recent conversation from the cache or the database.
5. It asks the retrieval service for the most relevant passages from the user's own documents (RAG), using embeddings in the vector database. Retrieval only searches that user's documents.
6. It sends the question, the history and the passages to the model service, which batches requests and enforces token limits.
7. The model streams tokens back, and the chat server forwards them over the open connection.
8. When done, the server saves the message to the database and records metrics: time to first token, tokens used and cost.

## Where things can go wrong

- **The model service is slow or down.** Use timeouts, retries with backoff and a circuit breaker ([40](../../hard/40-retries-circuit-breakers/README.md)), and a fallback such as a smaller model.
- **A user floods the system.** Token-based limits at the gateway protect shared capacity.
- **Document uploads spike.** The queue absorbs the burst, and workers catch up at their own pace.
- **A retry sends a message twice.** Use idempotency keys ([39](../../hard/39-idempotency/README.md)).
- **Private data leaks.** Apply least privilege ([46](../../hard/46-least-privilege-defence-in-depth/README.md)) and filter retrieval by owner.

## Back-of-the-envelope check

Use the [capacity estimator](../../easy/09-back-of-envelope/README.md) to size it. For example, with 1 million daily users sending 20 messages each, that is about 230 messages per second on average. With a peak factor of 3, plan for roughly 700 per second, and then estimate tokens per message to size the model service.

## Try it yourself

- Draw the same system for a company with only 100 users. What can you remove?
- Add a feature: "share a chat". Which concepts does it touch?
- Where would you use pub/sub ([36](../../hard/36-pubsub-event-driven/README.md)) here?

[Back to the index](../../README.md#the-50-concepts)
