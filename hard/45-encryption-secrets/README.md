# 45. Encryption and secrets

*Level: Hard*

## 1. One-line definition

Encryption scrambles data so only someone with the key can read it. Secrets are passwords and keys that must be kept private.

## 2. Everyday analogy

A locked box (encryption), and the key that you must never leave under the doormat (secrets management).

## 3. Diagram

```mermaid
flowchart LR
    P[Plain data] -- "encrypt with key" --> C[Scrambled data]
    C -- "decrypt with key" --> P2[Plain data]
    K[(Secrets manager)] -. "provides key" .-> P
```

## 4. How it works

1. Encryption in transit protects data moving over the network (HTTPS/TLS).
2. Encryption at rest protects stored data, such as disks, databases and backups.
3. Symmetric encryption uses one shared key and is fast. Asymmetric encryption uses a public and a private key and is used to share keys safely and to sign.
4. Hashing is one-way and is used for passwords (with salt and a slow algorithm). It is not encryption.
5. Keep secrets out of code and git. Use a secrets manager or environment variables, limit who can read them, and rotate them.
6. If a secret leaks, revoke it and create a new one. Deleting a commit is not enough.

## 5. Trade-offs

**Use it when:**

- Always for credentials, personal data and payments.

**Be careful when:**

- Inventing your own encryption.
- Putting API keys in front-end code or public repositories.

## 6. Real-world example

A database encrypts its disks, and the app reads the database password from a secrets manager.

## 7. AI-era note

Prompts and documents can contain private data. Protect them in transit and at rest, and never place API keys in prompts or client apps.

## 8. Common interview questions

**Q: Encryption vs hashing?**

A: Encryption can be reversed with a key. Hashing is one-way.

**Q: In transit vs at rest?**

A: In transit: while moving over the network. At rest: while stored.

**Q: What should you do if a key leaks?**

A: Revoke and replace it right away, then check for misuse.

## 9. Links

- [Previous: 44. Observability (logs, metrics, traces)](../../hard/44-observability/README.md)
- [Next: 46. Least privilege and defence in depth](../../hard/46-least-privilege-defence-in-depth/README.md)
- [Back to the index](../../README.md#the-50-concepts)
