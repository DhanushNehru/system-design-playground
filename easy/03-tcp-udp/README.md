# 3. TCP and UDP

*Level: Easy*

## 1. One-line definition

TCP delivers data reliably and in order. UDP sends data fast with no guarantees.

## 2. Everyday analogy

TCP is a registered letter with a receipt. UDP is a postcard: quick, but it may get lost.

## 3. Diagram

```mermaid
flowchart LR
    A[Sender] -- "TCP: connect, send, confirm, resend if lost" --> B[Receiver]
    C[Sender] -- "UDP: just send" --> D[Receiver]
```

## 4. How it works

1. TCP first sets up a connection with a handshake.
2. It numbers the data, the receiver confirms what arrived, and lost pieces are sent again.
3. It also slows down when the network is crowded, so it does not flood it.
4. UDP skips all of that. Each packet is sent on its own, with no connection and no resend.
5. Applications that use UDP can add their own light checks if they need them.

## 5. Trade-offs

**Use it when:**

- TCP: web pages, APIs, file transfer, email, anything where missing data would break things.
- UDP: live video, voice calls, games, DNS lookups, where fresh data matters more than old data.

**Be careful when:**

- TCP can add delay when packets are lost, because later data waits for the missing piece.
- UDP alone does not tell you if data arrived, so do not use it for payments.

## 6. Real-world example

A video call usually uses UDP-style transport. A dropped frame is skipped, which is better than freezing to catch up.

## 7. AI-era note

Streaming model replies usually travel over HTTP on top of TCP, so the words arrive complete and in order.

## 8. Common interview questions

**Q: When would you choose UDP over TCP?**

A: When speed and freshness matter more than perfect delivery, like live voice, video or games.

**Q: What does the TCP handshake do?**

A: It sets up the connection so both sides agree on starting numbers before data flows.

**Q: Is UDP always unreliable?**

A: The protocol itself gives no guarantees. Applications and newer protocols can add reliability on top.

## 9. Links

- [Previous: 2. DNS](../../easy/02-dns/README.md)
- [Next: 4. HTTP and HTTPS](../../easy/04-http-https/README.md)
- [Back to the index](../../README.md#the-50-concepts)
