import unittest
from demo import run_saga


class SagaTest(unittest.TestCase):
    def test_all_succeed(self):
        log = []
        self.assertTrue(run_saga([("a", lambda: None, lambda: None)], log))
        self.assertEqual(log, ["done: a"])

    def test_failure_undoes_in_reverse(self):
        log = []

        def boom():
            raise RuntimeError("x")

        steps = [("a", lambda: None, lambda: None),
                 ("b", lambda: None, lambda: None),
                 ("c", boom, lambda: None)]
        self.assertFalse(run_saga(steps, log))
        self.assertEqual(log[-2:], ["undone: b", "undone: a"])


if __name__ == "__main__":
    unittest.main()
