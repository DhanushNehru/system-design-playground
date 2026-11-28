import unittest
from demo import SlidingWindow, TokenBucket


class LimiterTest(unittest.TestCase):
    def test_bucket_burst_then_block(self):
        b = TokenBucket(2, 1)
        self.assertEqual([b.allow(0) for _ in range(3)], [True, True, False])

    def test_bucket_refills(self):
        b = TokenBucket(1, 1)
        b.allow(0)
        self.assertFalse(b.allow(0.5))
        self.assertTrue(b.allow(1.5))

    def test_bucket_cost(self):
        b = TokenBucket(10, 0)
        self.assertTrue(b.allow(0, cost=10))
        self.assertFalse(b.allow(0, cost=1))

    def test_window(self):
        w = SlidingWindow(2, 10)
        self.assertEqual([w.allow(t) for t in (0, 1, 2, 11)], [True, True, False, True])


if __name__ == "__main__":
    unittest.main()
