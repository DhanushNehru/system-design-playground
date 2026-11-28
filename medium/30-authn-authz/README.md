# 30. Authentication and authorization

*Level: Medium*

## 1. One-line definition

Authentication checks who you are. Authorization checks what you are allowed to do.

## 2. Everyday analogy

Showing your ID at the airport (authentication), then the boarding pass decides which plane you can board (authorization).

## 3. Diagram

```mermaid
sequenceDiagram
    participant U as User
    participant A as Auth service
    participant S as API
    U->>A: Log in (password + code)
    A-->>U: Token
    U->>S: Request + token
    S->>S: Is this user allowed to do this?
    S-->>U: Data or 403 Forbidden
```

## 4. How it works

1. Authentication: the user proves identity with a password, a code, a passkey or a login with another provider.
2. The server then issues a session cookie or a signed token (such as a JWT) that the client sends with each request.
3. Authorization: on each request the server checks the user's roles or permissions against the action.
4. Store passwords only as salted hashes made with a slow algorithm such as bcrypt or Argon2, never as plain text.
5. OAuth 2.0 and OpenID Connect are common standards for 'log in with...' and for letting an app act for a user with limited access.
6. Use short-lived tokens and turn on multi-factor authentication where you can.

## 5. Trade-offs

**Use it when:**

- Every system with user data.

**Be careful when:**

- Building your own cryptography.
- Checking permissions only in the front end. The server must always enforce them.

## 6. Real-world example

You log in once, and the app then lets you view only your own orders, not other people's.

## 7. AI-era note

AI agents need identities and permissions too, so they only reach what the user could (see concepts 46 and 50).

## 8. Common interview questions

**Q: What is the difference between authentication and authorization?**

A: Authentication is who you are. Authorization is what you may do.

**Q: How should passwords be stored?**

A: As salted hashes using a slow algorithm like bcrypt or Argon2.

**Q: Why check permissions on the server?**

A: Anything in the client can be changed by a user, so the server must be the final judge.

## 9. Links

- [Previous: 29. Message queues](../../medium/29-message-queues/README.md)
- [Next: 31. Sharding](../../hard/31-sharding/README.md)
- [Back to the index](../../README.md#the-50-concepts)
