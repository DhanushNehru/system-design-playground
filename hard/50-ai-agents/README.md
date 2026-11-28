# 50. AI agents

*Level: Hard*

## 1. One-line definition

An AI agent is a program that uses a model to decide on steps, calls tools to act, looks at the results and repeats until the job is done.

## 2. Everyday analogy

A new assistant with a list of things they may do. For small errands they just act, and for risky ones they ask you first.

## 3. Diagram

```mermaid
flowchart LR
    G[Goal] --> M[Model decides next step]
    M --> T{Tool allowed?}
    T -- No --> X[Block and report]
    T -- Yes --> H{Risky?}
    H -- Yes --> A[Ask a human]
    H -- No --> R[Run tool]
    A -- approved --> R
    R --> O[Observe result]
    O --> M
```

## 4. How it works

1. The agent gets a goal and a list of tools, such as search, a database or email.
2. The model proposes the next action. The program runs it and feeds the result back, in a loop.
3. Guardrails live in your code, not in the prompt: an allow-list of tools, argument checks, step and cost limits.
4. Risky or irreversible actions (sending money, deleting data, emailing customers) need human approval.
5. Treat all text the agent reads, such as web pages and emails, as untrusted, because it may contain instructions meant to trick it (prompt injection).
6. Log every step so you can review and replay what happened.

## 5. Trade-offs

**Use it when:**

- Multi-step tasks with clear goals, where the tools are well defined and mistakes can be caught or undone.

**Be careful when:**

- Giving broad permissions.
- Letting an agent take irreversible actions with no review.
- Using an agent when a fixed workflow would do the job.

## 6. Real-world example

A support agent searches the help docs and drafts a reply, but a person approves it before it is sent.

## 7. AI-era note

This is the AI-era pattern that ties together many earlier concepts: queues, idempotency, retries, least privilege, observability and human review.

## 8. Common interview questions

**Q: What is an agent loop?**

A: Decide, act with a tool, observe the result, and repeat until done or stopped.

**Q: Why require human approval?**

A: Because models can be wrong or manipulated, and some actions cannot be undone.

**Q: What is prompt injection?**

A: Hidden instructions in content the agent reads, trying to make it do something its owner did not intend.

## Try the demo

From this folder (Python 3.10 or newer, standard library only):

```bash
python demo.py          # prints a clear before/after
python -m unittest test_demo   # run the tests
```

## 9. Links

- [Previous: 49. Serving AI models](../../hard/49-serving-ai-models/README.md)
- [Back to the index](../../README.md#the-50-concepts)
