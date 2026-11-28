import unittest
from demo import serve


class CacheTest(unittest.TestCase):
    def test_no_cache_pays_full_price(self):
        self.assertEqual(serve(["a", "a"], use_cache=False), 100)

    def test_repeat_is_cheap(self):
        self.assertEqual(serve(["a", "a"], use_cache=True), 51)

    def test_all_unique_gets_no_benefit(self):
        self.assertEqual(serve(["a", "b"], True), serve(["a", "b"], False))


if __name__ == "__main__":
    unittest.main()
