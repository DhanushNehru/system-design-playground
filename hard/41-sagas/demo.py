"""A saga: a multi-step purchase where each step has an "undo" (compensation).

There is no single database transaction across services, so if a step fails
we run the undo actions of the steps that already succeeded, in reverse order.
"""
from typing import Callable, List, Tuple

Step = Tuple[str, Callable[[], None], Callable[[], None]]  # name, do, undo


def run_saga(steps: List[Step], log: List[str]) -> bool:
    done: List[Step] = []
    for name, do, undo in steps:
        try:
            do()
            log.append(f"done: {name}")
            done.append((name, do, undo))
        except Exception as exc:  # any failure triggers the rollback
            log.append(f"FAILED: {name} ({exc})")
            for done_name, _, done_undo in reversed(done):
                done_undo()
                log.append(f"undone: {done_name}")
            return False
    return True


if __name__ == "__main__":
    state = {"stock": 5, "charged": False}

    def reserve() -> None:
        state["stock"] -= 1

    def release() -> None:
        state["stock"] += 1

    def charge() -> None:
        state["charged"] = True

    def refund() -> None:
        state["charged"] = False

    def ship() -> None:
        raise RuntimeError("courier unavailable")

    log: List[str] = []
    ok = run_saga([("reserve stock", reserve, release),
                   ("charge card", charge, refund),
                   ("book shipping", ship, lambda: None)], log)
    print("\n".join(log))
    print("Success:", ok, "| final state:", state, "(back to where we started)")
