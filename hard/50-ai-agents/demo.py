"""An agent loop with tool permissions and human approval for risky actions.

The "model" here is a fixed plan, so the demo is predictable. The point is the guardrails:
1. The agent may only call tools on its allowed list.
2. Risky tools pause and ask a human first.
3. The loop has a step limit.
"""
from typing import Callable, Dict, List, Tuple

TOOLS: Dict[str, Callable[[str], str]] = {
    "search_docs": lambda arg: f"found 2 results for {arg!r}",
    "send_email": lambda arg: f"email sent to {arg}",
    "delete_records": lambda arg: f"deleted {arg}",
}
ALLOWED = {"search_docs", "send_email"}   # delete_records is not allowed at all
NEEDS_APPROVAL = {"send_email"}           # risky: a human must say yes


def run_agent(plan: List[Tuple[str, str]], approve: Callable[[str, str], bool],
              max_steps: int = 5) -> List[str]:
    log: List[str] = []
    for step, (tool, arg) in enumerate(plan):
        if step >= max_steps:
            log.append("stopped: step limit reached")
            break
        if tool not in ALLOWED:
            log.append(f"blocked: {tool} is not an allowed tool")
        elif tool in NEEDS_APPROVAL and not approve(tool, arg):
            log.append(f"declined by human: {tool}({arg})")
        else:
            log.append(f"ok: {TOOLS[tool](arg)}")
    return log


if __name__ == "__main__":
    plan = [("search_docs", "refund policy"),
            ("send_email", "customer@example.com"),
            ("delete_records", "all customers")]
    print("Human says YES to risky actions:")
    print("\n".join("  " + line for line in run_agent(plan, lambda t, a: True)))
    print("Human says NO:")
    print("\n".join("  " + line for line in run_agent(plan, lambda t, a: False)))
