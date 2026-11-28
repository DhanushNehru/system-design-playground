# 15. CDN

*Level: Medium*

## 1. One-line definition

A CDN (content delivery network) keeps copies of your files on servers around the world, close to users.

## 2. Everyday analogy

A chain of local shops stocking popular items, so nobody has to travel to the central warehouse.

## 3. Diagram

```mermaid
flowchart LR
    U[User in Mumbai] --> E[Nearby CDN edge]
    E -- "cache miss" --> O[(Origin server)]
    O --> E
    E --> U
```

## 4. How it works

1. Users are directed to a nearby edge server.
2. If the edge has the file, it answers straight away (a cache hit).
3. If not, it fetches from your origin server, keeps a copy and serves it.
4. Copies expire based on cache headers or a TTL, or you can purge them.
5. A CDN works best for static files such as images, scripts, videos and downloads.

## 5. Trade-offs

**Use it when:**

- Static assets, images, video, software downloads.
- To protect the origin from traffic spikes.

**Be careful when:**

- Personal or fast-changing content needs care, or it should not be cached at all.
- Stale files can linger if you forget cache rules or purging.

## 6. Real-world example

A recipe site serves its photos from a CDN so pages load quickly everywhere.

## 7. AI-era note

Large model files and static assets can be delivered by a CDN, but personalised AI answers usually cannot be cached publicly.

## 8. Common interview questions

**Q: What is an origin server?**

A: Your own server that holds the original content.

**Q: What is a cache miss at the edge?**

A: The edge does not have the file, so it fetches it from the origin.

**Q: How do you update a file already on the CDN?**

A: Wait for the TTL, purge it, or give it a new file name, like app.v2.js.

## 9. Links

- [Previous: 14. Stateless services](../../medium/14-stateless-services/README.md)
- [Next: 16. Caching](../../medium/16-caching/README.md)
- [Back to the index](../../README.md#the-50-concepts)
