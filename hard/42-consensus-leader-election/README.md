# 42. Consensus and leader election

*Level: Hard*

## 1. One-line definition

Consensus is how a group of machines agrees on one value, even if some fail. Leader election picks one machine to be in charge.

## 2. Everyday analogy

A committee that must agree on one decision, where a majority vote counts and one member chairs the meeting.

## 3. Diagram

```mermaid
flowchart LR
    L[Leader] -- "heartbeat" --> F1[Follower]
    L -- "heartbeat" --> F2[Follower]
    F1 -. "no heartbeat: start election" .-> F1
```

## 4. How it works

1. A group of nodes needs one agreed order of events, for example who the leader is or what the latest config is.
2. Protocols such as Raft and Paxos get agreement through majority votes (a quorum).
3. With 2f+1 nodes, the group keeps working when up to f nodes fail. That is why clusters usually have 3 or 5 nodes.
4. In Raft, nodes start elections when they stop hearing from the leader, and a node needs a majority of votes to win.
5. Safety means never having two valid leaders in the same term. Majority rules help prevent split brain.
6. Most teams use ready-made systems (such as etcd or ZooKeeper) instead of writing consensus themselves. The demo here is only a toy using heartbeats.

## 5. Trade-offs

**Use it when:**

- Cluster coordination, locks, configuration and databases that need one agreed order.

**Be careful when:**

- Writing your own consensus protocol.
- Using a consensus system for big data. It is meant for small, important state.

## 6. Real-world example

A database cluster elects a new leader within seconds when the old one crashes.

## 7. AI-era note

Training jobs and model-serving clusters use coordination services to decide which node does which job.

## 8. Common interview questions

**Q: Why do clusters use odd numbers of nodes?**

A: A majority is still possible after failures, and an extra even node adds little fault tolerance.

**Q: What is split brain?**

A: Two parts of a cluster both think they are in charge.

**Q: What is a quorum?**

A: A majority of the nodes, whose agreement is needed to decide.

## Try the demo

From this folder (Python 3.10 or newer, standard library only):

```bash
python demo.py          # prints a clear before/after
python -m unittest test_demo   # run the tests
```

## 9. Links

- [Previous: 41. Distributed transactions and sagas](../../hard/41-sagas/README.md)
- [Next: 43. High availability and failover](../../hard/43-high-availability-failover/README.md)
- [Back to the index](../../README.md#the-50-concepts)
