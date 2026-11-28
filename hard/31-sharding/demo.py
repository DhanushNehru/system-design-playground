"""Sharding: split data across several databases by key.

This simple version uses hash(key) % number_of_shards.
See 32-consistent-hashing for what goes wrong when the shard count changes.
"""
import hashlib
from typing import Dict, List


def shard_for(key: str, shards: int) -> int:
    digest = hashlib.sha256(key.encode()).digest()
    return int.from_bytes(digest[:8], "big") % shards


def distribute(keys: List[str], shards: int) -> Dict[int, List[str]]:
    out: Dict[int, List[str]] = {i: [] for i in range(shards)}
    for k in keys:
        out[shard_for(k, shards)].append(k)
    return out


if __name__ == "__main__":
    keys = [f"user{i}" for i in range(1000)]
    placement = distribute(keys, 4)
    for shard, items in placement.items():
        print(f"Shard {shard}: {len(items)} users")

    moved = sum(1 for k in keys if shard_for(k, 4) != shard_for(k, 5))
    print(f"\nAdd a 5th shard with hash % N: {moved} of {len(keys)} keys must move!")
