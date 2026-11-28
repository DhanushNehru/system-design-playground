# 44. Observability (logs, metrics, traces)

*Level: Hard*

## 1. One-line definition

Observability is being able to understand what your system is doing from the data it produces: logs, metrics and traces.

## 2. Everyday analogy

A car dashboard (metrics), a black-box recorder (logs) and a GPS trail of one trip (traces).

## 3. Diagram

```mermaid
flowchart LR
    S[Services] --> L[Logs: what happened]
    S --> M[Metrics: numbers over time]
    S --> T[Traces: one request's path]
    L --> D[Dashboards and alerts]
    M --> D
    T --> D
```

## 4. How it works

1. Logs are timestamped records of events. Use structured logs (JSON) so they are searchable.
2. Metrics are numbers over time, such as requests per second, error rate and latency percentiles.
3. Traces follow one request across many services, with the time spent in each step. A shared trace id ties the steps together.
4. Alerts should fire on symptoms users feel (errors, slowness), and point to a runbook.
5. Do not log secrets or personal data.
6. Common starting metrics: rate, errors and duration for each service.

## 5. Trade-offs

**Use it when:**

- Every production system, especially one with many services.

**Be careful when:**

- Alert noise that people learn to ignore.
- Logging everything forever. It costs money and can leak data.

## 6. Real-world example

When checkout is slow, a trace shows that 80% of the time is spent waiting on one payment call.

## 7. AI-era note

Track AI-specific signals too: tokens used, cost per request, time to first token, error and refusal rates, and sampled outputs for quality review.

## 8. Common interview questions

**Q: Logs vs metrics vs traces?**

A: Logs are events, metrics are numbers over time, traces follow one request across services.

**Q: What is a good alert?**

A: One that signals user-visible trouble and tells someone what to do.

**Q: Why use a trace id?**

A: It links all the steps of one request across services.

## 9. Links

- [Previous: 43. High availability and failover](../../hard/43-high-availability-failover/README.md)
- [Next: 45. Encryption and secrets](../../hard/45-encryption-secrets/README.md)
- [Back to the index](../../README.md#the-50-concepts)
