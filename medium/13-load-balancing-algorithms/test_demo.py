import unittest
from demo import Pool


class PoolTest(unittest.TestCase):
    def test_round_robin_cycles(self):
        p = Pool(["A", "B"])
        self.assertEqual([p.round_robin() for _ in range(4)], ["A", "B", "A", "B"])

    def test_least_connections(self):
        p = Pool(["A", "B", "C"])
        p.active.update({"A": 3, "B": 1, "C": 2})
        self.assertEqual(p.least_connections(), "B")

    def test_hash_is_stable(self):
        p = Pool(["A", "B", "C"])
        self.assertEqual(p.hash_key("ana"), p.hash_key("ana"))


if __name__ == "__main__":
    unittest.main()
