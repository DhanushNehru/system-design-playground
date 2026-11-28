# 41. Distributed transactions and sagas

*Level: Hard*

## 1. One-line definition

A saga is a series of local steps across services, where each step has an undo action to run if a later step fails.

## 2. Everyday analogy

Booking a holiday: flight, hotel, car. If the car fails, you cancel the hotel and the flight.

## 3. Diagram

```mermaid
flowchart LR
    A[Reserve stock] --> B[Charge card] --> C[Book shipping]
    C -. "fails" .-> U2[Refund card]
    U2 -.-> U1[Release stock]
```

## 4. How it works

1. A single database transaction cannot easily span several services.
2. A saga breaks the job into steps. Each service does its step in its own local transaction.
3. Every step has a compensating action that undoes it, such as a refund for a charge.
4. If a step fails, the saga runs the compensations for the finished steps, usually in reverse order.
5. Sagas are coordinated either by a central orchestrator, or by services reacting to each other's events (choreography).
6. Compensation is not a perfect rollback: in between, other users may see the in-progress state. Steps and compensations should be idempotent.

## 5. Trade-offs

**Use it when:**

- Multi-service business flows such as orders, bookings and payments.

**Be careful when:**

- When one database transaction can do the job.
- Actions that cannot be undone, such as an email already sent. Put these last.

## 6. Real-world example

An order flow reserves stock, charges the card and books shipping, and refunds and releases stock if shipping fails.

## 7. AI-era note

Multi-step AI agent workflows face the same problem. Plan an undo for each side effect, or ask a human before irreversible steps.

## 8. Common interview questions

**Q: What is a compensating action?**

A: An action that undoes the effect of an earlier step, like a refund.

**Q: Orchestration vs choreography?**

A: Orchestration uses a central coordinator. Choreography has services react to each other's events.

**Q: Why not just use a distributed transaction?**

A: Two-phase commit across services is slow, can block, and is not available in many systems.

## Try the demo

From this folder (Python 3.10 or newer, standard library only):

```bash
python demo.py          # prints a clear before/after
python -m unittest test_demo   # run the tests
```

## 9. Links

- [Previous: 40. Retries, backoff and circuit breakers](../../hard/40-retries-circuit-breakers/README.md)
- [Next: 42. Consensus and leader election](../../hard/42-consensus-leader-election/README.md)
- [Back to the index](../../README.md#the-50-concepts)
