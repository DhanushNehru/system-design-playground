import unittest
from demo import distribute, shard_for


class ShardTest(unittest.TestCase):
    def test_stable(self):
        self.assertEqual(shard_for("a", 4), shard_for("a", 4))

    def test_in_range(self):
        self.assertTrue(all(0 <= shard_for(f"k{i}", 3) < 3 for i in range(100)))

    def test_roughly_even(self):
        sizes = [len(v) for v in distribute([f"k{i}" for i in range(4000)], 4).values()]
        self.assertTrue(all(800 < s < 1200 for s in sizes))


if __name__ == "__main__":
    unittest.main()
