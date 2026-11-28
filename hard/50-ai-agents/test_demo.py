import unittest
from demo import run_agent


class AgentTest(unittest.TestCase):
    def test_disallowed_tool_is_blocked(self):
        log = run_agent([("delete_records", "x")], lambda t, a: True)
        self.assertTrue(log[0].startswith("blocked"))

    def test_risky_tool_needs_approval(self):
        plan = [("send_email", "a@b.c")]
        self.assertTrue(run_agent(plan, lambda t, a: True)[0].startswith("ok"))
        self.assertTrue(run_agent(plan, lambda t, a: False)[0].startswith("declined"))

    def test_safe_tool_needs_no_approval(self):
        log = run_agent([("search_docs", "q")], lambda t, a: False)
        self.assertTrue(log[0].startswith("ok"))

    def test_step_limit(self):
        plan = [("search_docs", "q")] * 4
        log = run_agent(plan, lambda t, a: True, max_steps=2)
        self.assertEqual(log[-1], "stopped: step limit reached")


if __name__ == "__main__":
    unittest.main()
