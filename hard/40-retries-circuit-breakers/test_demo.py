import random
import unittest
from demo import CircuitBreaker, make_flaky, retry_with_backoff


class RetryTest(unittest.TestCase):
    def test_backoff_doubles(self):
        calls = {"n": 0}

        def f():
            calls["n"] += 1
            if calls["n"] < 4:
                raise ConnectionError
            return "ok"

        waits = []
        self.assertEqual(retry_with_backoff(f, waits=waits), "ok")
        self.assertEqual(waits, [0.5, 1.0, 2.0])

    def test_jitter_waits_stay_within_backoff_limit(self):
        waits = []
        self.assertEqual(retry_with_backoff(make_flaky(4), waits=waits, jitter=True,
                                            rng=random.Random(1)), "ok")
        self.assertEqual(len(waits), 4)
        for attempt, wait in enumerate(waits):
            self.assertGreaterEqual(wait, 0)
            self.assertLessEqual(wait, 0.5 * 2 ** attempt)

    def test_jitter_is_repeatable_with_a_seed(self):
        first, second = [], []
        retry_with_backoff(make_flaky(3), waits=first, jitter=True, rng=random.Random(7))
        retry_with_backoff(make_flaky(3), waits=second, jitter=True, rng=random.Random(7))
        self.assertEqual(first, second)
        self.assertNotEqual(first, [0.5, 1.0, 2.0])

    def test_gives_up(self):
        def f():
            raise ConnectionError

        with self.assertRaises(ConnectionError):
            retry_with_backoff(f, max_tries=2, waits=[])


class BreakerTest(unittest.TestCase):
    def fail(self):
        raise ConnectionError

    def test_opens_then_recovers(self):
        cb = CircuitBreaker(2, cooldown=5)
        for t in (0, 1):
            with self.assertRaises(ConnectionError):
                cb.call(self.fail, now=t)
        with self.assertRaises(RuntimeError):
            cb.call(lambda: "ok", now=2)
        self.assertEqual(cb.call(lambda: "ok", now=7), "ok")


if __name__ == "__main__":
    unittest.main()
