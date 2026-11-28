import unittest
from demo import build_index, full_scan, indexed_lookup


class IndexTest(unittest.TestCase):
    def setUp(self):
        self.rows = [(i, f"u{i}") for i in range(1000)]

    def test_scan_checks_until_found(self):
        self.assertEqual(full_scan(self.rows, 9), 10)

    def test_index_finds(self):
        idx = build_index(self.rows)
        self.assertTrue(indexed_lookup(idx, 500))
        self.assertFalse(indexed_lookup(idx, 5000))


if __name__ == "__main__":
    unittest.main()
