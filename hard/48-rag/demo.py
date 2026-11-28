"""A toy RAG pipeline: retrieve first, then answer ONLY from what was retrieved.

No external APIs. The "generator" just quotes the best-matching passage,
which keeps the demo honest: if nothing relevant is found, it says so.
"""
import re
from typing import List, Optional, Tuple

PASSAGES = [
    "Refunds are available within 30 days of purchase with a receipt.",
    "Shipping usually takes 3 to 5 business days inside the country.",
    "Support is open Monday to Friday from 9am to 5pm.",
]
STOP = {"the", "a", "is", "are", "of", "to", "do", "i", "how", "what", "can", "my", "with", "in", "of"}


def words(text: str) -> set:
    return {w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP}


def retrieve(question: str, passages: List[str], min_overlap: int = 1) -> Optional[Tuple[str, int]]:
    """Return the passage sharing the most words with the question."""
    q = words(question)
    best = max(passages, key=lambda p: len(q & words(p)))
    overlap = len(q & words(best))
    return (best, overlap) if overlap >= min_overlap else None


def answer(question: str, passages: List[str] = PASSAGES) -> str:
    hit = retrieve(question, passages)
    if hit is None:
        return "I don't know. Nothing in my documents covers that."
    return f"According to the docs: {hit[0]}"


if __name__ == "__main__":
    for q in ["How long do refunds take?", "When is support open?", "Do you sell gift cards for pets?"]:
        print("Q:", q)
        print("A:", answer(q), "\n")
