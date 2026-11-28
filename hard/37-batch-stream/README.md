# 37. Batch and stream processing

*Level: Hard*

## 1. One-line definition

Batch processing handles a large pile of data at set times. Stream processing handles each event as it arrives.

## 2. Everyday analogy

Batch: washing all the laundry on Sunday. Stream: washing each dish right after you use it.

## 3. Diagram

```mermaid
flowchart LR
    subgraph Batch
      B1[(Daily data)] --> B2[Nightly job] --> B3[Report]
    end
    subgraph Stream
      S1[Events] --> S2[Live processor] --> S3[Live dashboard]
    end
```

## 4. How it works

1. Batch jobs read lots of stored data, process it together and write results, often on a schedule. They are efficient and simpler to reason about.
2. Stream processors read events continuously and update results within seconds or less.
3. Batch gives high throughput with delay. Streaming gives low latency but needs care for ordering, late events and failures.
4. Many systems use both: streaming for fresh numbers, batch to correct or recompute.
5. Common stream tools read from a log such as Kafka; common batch tools include Spark and scheduled SQL jobs.

## 5. Trade-offs

**Use it when:**

- Batch: reports, billing runs, training data prep.
- Stream: fraud alerts, live metrics, notifications.

**Be careful when:**

- Streaming when a daily answer is enough. It costs more to build and run.
- Batch when users need results now.

## 6. Real-world example

A delivery app sends live driver locations through a stream, and builds weekly earnings reports in a batch job.

## 7. AI-era note

Training and re-embedding large datasets are batch jobs. Detecting abuse in live chats is a streaming job.

## 8. Common interview questions

**Q: When is batch better than streaming?**

A: When delay is fine and you want simpler, cheaper, high-throughput processing.

**Q: What is a late event?**

A: An event that arrives after the time window it belongs to has already been processed.

**Q: Can you combine them?**

A: Yes. Many systems stream for speed and run batch jobs to correct and recompute.

## 9. Links

- [Previous: 36. Pub/sub and event-driven design](../../hard/36-pubsub-event-driven/README.md)
- [Next: 38. Service discovery](../../hard/38-service-discovery/README.md)
- [Back to the index](../../README.md#the-50-concepts)
