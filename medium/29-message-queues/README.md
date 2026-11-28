# 29. Message queues

*Level: Medium*

## 1. One-line definition

A message queue holds tasks so that one part of a system can hand work to another and carry on.

## 2. Everyday analogy

Order tickets in a restaurant: the waiter hangs the ticket, and the cook takes the next one when ready.

## 3. Diagram

```mermaid
flowchart LR
    P[Producer: web server] --> Q[[Queue]]
    Q --> W1[Worker 1]
    Q --> W2[Worker 2]
```

## 4. How it works

1. A producer puts a message on the queue and moves on.
2. One or more workers take messages and process them at their own pace.
3. The queue absorbs bursts. If workers are slow, messages wait instead of being lost.
4. Workers confirm (acknowledge) a message when done. If a worker crashes first, the message can be delivered again.
5. This often means at-least-once delivery, so handlers should be idempotent (see concept 39).
6. Failing messages can go to a dead-letter queue for inspection.

## 5. Trade-offs

**Use it when:**

- Sending emails, resizing images, payments follow-ups, anything slow or bursty.

**Be careful when:**

- Anything that needs an answer right now, in the same request.
- Ignoring retries and duplicates.

## 6. Real-world example

After you place an order, the receipt email is sent by a worker a moment later.

## 7. AI-era note

Long AI jobs like summarising a big file are often queued, so users get an instant 'we are working on it'.

## 8. Common interview questions

**Q: Why use a queue?**

A: To decouple parts of a system, absorb bursts and process work in the background.

**Q: What is a dead-letter queue?**

A: A place for messages that keep failing, so you can inspect them.

**Q: Why can messages arrive twice?**

A: If a worker fails before acknowledging, the message is delivered again, so handlers should be safe to repeat.

## Try the demo

From this folder (Python 3.10 or newer, standard library only):

```bash
python demo.py          # prints a clear before/after
python -m unittest test_demo   # run the tests
```

## 9. Links

- [Previous: 28. Monolith and microservices](../../medium/28-monolith-microservices/README.md)
- [Next: 30. Authentication and authorization](../../medium/30-authn-authz/README.md)
- [Back to the index](../../README.md#the-50-concepts)
