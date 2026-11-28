"""Serving AI models: request batching, streaming and token limits (simulated).

A "model" is slow per call but can handle several prompts at once.
Batching groups waiting requests. Streaming sends words as they are ready.
"""
from typing import Iterator, List

MAX_PROMPT_TOKENS = 20
CALL_COST_MS = 100  # fixed cost of one model call, no matter the batch size


def count_tokens(text: str) -> int:
    return len(text.split())  # crude: real tokenizers split words into pieces


def check_limit(prompt: str) -> str:
    if count_tokens(prompt) > MAX_PROMPT_TOKENS:
        raise ValueError(f"prompt too long: {count_tokens(prompt)} > {MAX_PROMPT_TOKENS} tokens")
    return prompt


def serve_one_by_one(prompts: List[str]) -> int:
    return len(prompts) * CALL_COST_MS


def serve_batched(prompts: List[str], batch_size: int = 4) -> int:
    calls = -(-len(prompts) // batch_size)  # ceiling division
    return calls * CALL_COST_MS


def stream(answer: str) -> Iterator[str]:
    """Yield one word at a time so the user sees text right away."""
    for word in answer.split():
        yield word + " "


if __name__ == "__main__":
    prompts = [f"question {i}" for i in range(8)]
    print(f"One by one: {serve_one_by_one(prompts)} ms total")
    print(f"Batched (4): {serve_batched(prompts)} ms total")
    try:
        check_limit("word " * 30)
    except ValueError as e:
        print("Token limit:", e)
    print("Streaming  : ", end="")
    for chunk in stream("Caching answers saves money and time"):
        print(chunk, end="", flush=True)
    print()
