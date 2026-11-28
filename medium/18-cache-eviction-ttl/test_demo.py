import unittest
from demo import LRUCache


class LRUTest(unittest.TestCase):
    def test_evicts_least_recently_used(self):
        c = LRUCache(2)
        c.put("a", "1")
        c.put("b", "2")
        c.get("a")
        c.put("c", "3")
        self.assertIsNone(c.get("b"))
        self.assertEqual(c.get("a"), "1")

    def test_ttl_expires(self):
        t = [0.0]
        c = LRUCache(5, ttl=5, clock=lambda: t[0])
        c.put("a", "1")
        t[0] = 4
        self.assertEqual(c.get("a"), "1")
        t[0] = 5
        self.assertIsNone(c.get("a"))


if __name__ == "__main__":
    unittest.main()
