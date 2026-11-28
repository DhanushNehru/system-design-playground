# 49. Serving AI models

*Level: Hard*

## 1. One-line definition

Serving an AI model means running it so many users can call it quickly and affordably: batching, streaming, caching and limits.

## 2. Everyday analogy

A busy kitchen with an expensive oven: you cook several dishes at once, serve courses as they are ready, and set limits on order size.

## 3. Diagram

```mermaid
flowchart LR
    U[Users] --> G[Gateway: auth, limits]
    G --> C{Cached answer?}
    C -- Yes --> U
    C -- No --> Q[[Request queue]]
    Q --> B[Batcher] --> M[Model on GPU]
    M -- "stream tokens" --> U
```

## 4. How it works

1. Models are costly to run, so GPUs are shared: requests are grouped into batches to use the hardware well.
2. Batching increases throughput but can add a little wait, so serving systems balance the two.
3. Streaming sends tokens as they are produced, so users see text sooner. Time to first token is a key measure.
4. Token limits cap the prompt size and the reply size, which controls cost and memory.
5. Caching answers (and, in some systems, the shared start of prompts) saves repeated work.
6. Add rate limits by tokens, queueing, timeouts, fallbacks to a smaller model, and monitoring of cost and latency.

## 5. Trade-offs

**Use it when:**

- Any product that calls a model for many users.

**Be careful when:**

- Unlimited prompts and replies.
- Ignoring queueing: under load, waiting time can dominate.

## 6. Real-world example

A chat app streams its replies, caps prompts at a set length, and returns cached answers to common questions.

## 7. AI-era note

This whole concept is the AI-era focus: batching, streaming, caching and token limits are the main levers on cost and speed.

## 8. Common interview questions

**Q: Why batch requests?**

A: A GPU does much more work per second when it handles several requests together.

**Q: Why stream the response?**

A: Users see the first words sooner, which feels faster even if the total time is the same.

**Q: Why limit tokens?**

A: To control cost, memory and delay, and to prevent abuse.

## Try the demo

From this folder (Python 3.10 or newer, standard library only):

```bash
python demo.py          # prints a clear before/after
python -m unittest test_demo   # run the tests
```

## 9. Links

- [Previous: 48. RAG (retrieval-augmented generation)](../../hard/48-rag/README.md)
- [Next: 50. AI agents](../../hard/50-ai-agents/README.md)
- [Back to the index](../../README.md#the-50-concepts)
