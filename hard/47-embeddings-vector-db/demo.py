"""Toy embeddings and cosine-similarity search.

Real embeddings come from a neural network and have hundreds of dimensions.
Here we count how often each of a few words appears, to show the idea:
similar texts become nearby points, and we find neighbours by angle.
"""
import math
import re
from typing import Dict, List, Tuple

VOCAB = ["cat", "dog", "pet", "car", "engine", "road", "fur", "wheel"]


def embed(text: str) -> List[float]:
    words = re.findall(r"[a-z]+", text.lower())
    return [float(words.count(w)) for w in VOCAB]


def cosine(a: List[float], b: List[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    norm = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))
    return dot / norm if norm else 0.0


def nearest(query: str, docs: Dict[str, str], k: int = 2) -> List[Tuple[str, float]]:
    q = embed(query)
    scored = [(name, cosine(q, embed(text))) for name, text in docs.items()]
    return sorted(scored, key=lambda s: -s[1])[:k]


if __name__ == "__main__":
    docs = {
        "doc-pets": "A cat and a dog are a pet with soft fur",
        "doc-cars": "A car engine drives the wheel on the road",
        "doc-mixed": "My dog rides in the car",
    }
    for q in ["my pet cat has fur", "engine and wheel trouble"]:
        print(f"Query: {q!r}")
        for name, score in nearest(q, docs):
            print(f"   {name:10} similarity {score:.2f}")
