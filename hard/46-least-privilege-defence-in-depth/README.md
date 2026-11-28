# 46. Least privilege and defence in depth

*Level: Hard*

## 1. One-line definition

Least privilege gives each person or program only the access it needs. Defence in depth adds several layers of protection, so one failure is not a disaster.

## 2. Everyday analogy

A castle: a moat, a wall, a locked door and a guard. And the cook gets the kitchen key, not the treasury key.

## 3. Diagram

```mermaid
flowchart LR
    A[Attacker] --> F[Firewall]
    F --> G[Authentication]
    G --> P[Permission checks]
    P --> E[Encrypted data]
    E --> D[(Data)]
```

## 4. How it works

1. Give accounts, services and tokens the smallest permissions that let them do their job.
2. Use separate accounts per service, so one stolen key does not open everything.
3. Layer protections: network rules, authentication, authorization, input validation, encryption, monitoring and backups.
4. Assume any single layer can fail.
5. Review permissions regularly and remove what is unused.
6. Log sensitive actions so you can spot and investigate abuse.

## 5. Trade-offs

**Use it when:**

- Every system, especially cloud accounts, databases and automation.

**Be careful when:**

- Giving admin rights 'just to make it work'.
- Relying on one control, like a firewall, to keep you safe.

## 6. Real-world example

The service that renders thumbnails can read the image bucket but cannot touch customer data.

## 7. AI-era note

AI agents should get narrow tools and read-only access by default, because a prompt or a bad document may trick them into misusing broader powers.

## 8. Common interview questions

**Q: What is least privilege?**

A: Giving only the access needed for the job, and no more.

**Q: What is defence in depth?**

A: Using several layers of protection, so that one failure does not expose everything.

**Q: Why does it matter for automation?**

A: Programs and agents can be tricked or buggy, so limits reduce the damage.

## 9. Links

- [Previous: 45. Encryption and secrets](../../hard/45-encryption-secrets/README.md)
- [Next: 47. Embeddings and vector databases](../../hard/47-embeddings-vector-db/README.md)
- [Back to the index](../../README.md#the-50-concepts)
