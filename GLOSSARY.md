# System design glossary

Use this page to look up unfamiliar terms while reading the [50 concepts](README.md#the-50-concepts).

| Term | Meaning | Learn more |
| --- | --- | --- |
| ACID | Four properties of reliable database transactions: atomicity, consistency, isolation and durability. | [ACID](medium/23-acid/README.md) |
| API | An application programming interface defines how one program can request data or actions from another. | [APIs](easy/05-apis/README.md) |
| Atomicity | All changes in a transaction succeed together, or none of them take effect. | [ACID](medium/23-acid/README.md) |
| Autoscaling | Automatically adding or removing computing capacity as demand changes. | [Autoscaling](medium/21-autoscaling/README.md) |
| Backoff | Waiting before another retry, often for an increasing amount of time after each failure. | [Retries and circuit breakers](hard/40-retries-circuit-breakers/README.md) |
| Batch processing | Processing a group of records together rather than handling each one immediately. | [Batch and stream processing](hard/37-batch-stream/README.md) |
| Cache | A faster place to keep copies of data or computed results so repeated requests need less work. | [Caching](medium/16-caching/README.md) |
| Cache-aside | The application checks the cache first. On a miss, it reads from the original data source and fills the cache. | [Cache strategies](medium/17-cache-strategies/README.md) |
| Cache hit | A request finds the data it needs in the cache. A cache miss means the data must be fetched or computed elsewhere. | [Caching](medium/16-caching/README.md) |
| CAP theorem | During a network partition, a distributed system cannot guarantee both strong consistency and availability for every request. | [CAP theorem](hard/33-cap-theorem/README.md) |
| CDN | A content delivery network serves cached content from locations closer to users. | [CDN](medium/15-cdn/README.md) |
| Circuit breaker | A mechanism that temporarily stops calls to a repeatedly failing service, usually allowing limited trial calls before resuming normal traffic. | [Retries and circuit breakers](hard/40-retries-circuit-breakers/README.md) |
| Client | A program or device that requests data or a service from another system. | [Client and server](easy/01-client-server/README.md) |
| Consensus | A process for distributed machines to agree on a value or order of events, even when some machines fail. | [Consensus and leader election](hard/42-consensus-leader-election/README.md) |
| Consistent hashing | A method of assigning keys to nodes that limits how many keys must move when nodes join or leave. | [Consistent hashing](hard/32-consistent-hashing/README.md) |
| Denormalization | Duplicating or pre-combining data to make reads faster, at the cost of extra storage and update coordination. | [Denormalization](hard/35-denormalization/README.md) |
| DNS | The Domain Name System translates names such as example.com into information such as IP addresses. | [DNS](easy/02-dns/README.md) |
| Durability | A committed database transaction remains saved despite failures that the database is designed to survive. | [ACID](medium/23-acid/README.md) |
| Embedding | A list of numbers representing features or meaning in data such as text or images, often used to compare similarity. | [Embeddings and vector databases](hard/47-embeddings-vector-db/README.md) |
| Eventual consistency | If updates stop, replicas eventually converge to the same value. Reads can return older values before convergence. | [Consistency models](hard/34-consistency-models/README.md) |
| Failover | Switching work to a backup component when the primary component fails. | [High availability and failover](hard/43-high-availability-failover/README.md) |
| Horizontal scaling | Adding more machines or service instances to increase capacity. | [Scaling](medium/11-scaling/README.md) |
| Idempotency | Repeating an operation has the same intended effect as performing it once. | [Idempotency](hard/39-idempotency/README.md) |
| Index | An additional data structure that helps a database locate records without examining every row. | [Indexes](medium/24-indexes/README.md) |
| Latency | The time taken to complete a request or operation, often measured in milliseconds. | [Latency and throughput](easy/08-latency-throughput/README.md) |
| Leader election | Selecting one machine to coordinate a group of machines, often choosing a replacement when the leader fails. | [Consensus and leader election](hard/42-consensus-leader-election/README.md) |
| Load balancer | A component that distributes incoming requests among available servers. | [Load balancers](medium/12-load-balancers/README.md) |
| LRU | Least recently used is a cache eviction policy that removes the item that has gone unused the longest. | [Cache eviction and TTL](medium/18-cache-eviction-ttl/README.md) |
| Message queue | A place to hold messages until a consumer can process them, allowing producers and consumers to work at different speeds. | [Message queues](medium/29-message-queues/README.md) |
| Microservice | A smaller service that handles a particular responsibility and can be deployed independently of other services. | [Monolith and microservices](medium/28-monolith-microservices/README.md) |
| p99 | The 99th percentile is a value at or below which about 99% of measurements fall. For latency, it helps reveal unusually slow requests hidden by averages. | [Latency and throughput](easy/08-latency-throughput/README.md) |
| Pub/sub | Publish/subscribe lets producers send events to a topic and lets interested consumers receive those events without producers addressing each consumer directly. | [Pub/sub and event-driven design](hard/36-pubsub-event-driven/README.md) |
| Quorum | The minimum number of participating nodes needed to agree or complete an operation, often a majority. | [Consensus and leader election](hard/42-consensus-leader-election/README.md) |
| Replication | Keeping copies of the same data on multiple machines to improve availability or read capacity. | [Replication](medium/25-replication/README.md) |
| Saga | A sequence of local transactions across services with compensating actions for completed steps if a later step fails. Compensation is not necessarily an exact rollback. | [Distributed transactions and sagas](hard/41-sagas/README.md) |
| Shard | A subset of a larger dataset stored separately from its other subsets, often on another database server. | [Sharding](hard/31-sharding/README.md) |
| Stateless service | A service that does not depend on user-specific state stored inside an instance between requests. Persistent state can live in a shared external store. | [Stateless services](medium/14-stateless-services/README.md) |
| Stream processing | Processing events continuously as they arrive, rather than waiting for a scheduled batch. | [Batch and stream processing](hard/37-batch-stream/README.md) |
| Throughput | The amount of work a system completes per unit of time, such as requests per second. | [Latency and throughput](easy/08-latency-throughput/README.md) |
| TTL | Time to live is the period for which an item remains valid before it expires. In a cache, it limits how long an entry can be reused. | [Cache eviction and TTL](medium/18-cache-eviction-ttl/README.md) |
| Vertical scaling | Increasing the capacity of an existing machine, for example by adding memory or CPU resources. | [Scaling](medium/11-scaling/README.md) |
| WebSocket | A persistent connection that allows a client and server to send messages in both directions. | [WebSockets](easy/07-websockets/README.md) |
| Write-through | A cache strategy that updates the underlying data store and the cache as part of a write. | [Cache strategies](medium/17-cache-strategies/README.md) |
