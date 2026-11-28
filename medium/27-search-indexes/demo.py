"""A tiny search engine built on an inverted index.

An inverted index maps each word to the documents that contain it,
like the index at the back of a book.
"""
import re
from collections import defaultdict
from typing import Dict, List, Set

STOP_WORDS = {"the", "a", "is", "of", "and", "to"}


def tokenize(text: str) -> List[str]:
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP_WORDS]


def build_index(docs: Dict[int, str]) -> Dict[str, Set[int]]:
    index: Dict[str, Set[int]] = defaultdict(set)
    for doc_id, text in docs.items():
        for word in tokenize(text):
            index[word].add(doc_id)
    return index


def search(index: Dict[str, Set[int]], query: str) -> List[int]:
    """Return ids of documents containing ALL the query words."""
    sets = [index.get(w, set()) for w in tokenize(query)]
    return sorted(set.intersection(*sets)) if sets else []


if __name__ == "__main__":
    docs = {
        1: "The cache stores popular data close to the user",
        2: "A load balancer spreads traffic across servers",
        3: "A CDN is a cache of files near the user",
    }
    index = build_index(docs)
    print("Index for 'cache':", sorted(index["cache"]))
    for q in ["cache", "cache user", "balancer cache"]:
        print(f"Search {q!r:18} -> docs {search(index, q)}")
