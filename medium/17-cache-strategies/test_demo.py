import unittest
from demo import CacheAside, Store, WriteBack, WriteThrough


class StrategyTest(unittest.TestCase):
    def test_cache_aside_fills_on_miss(self):
        db = Store()
        db.data["k"] = "v"
        c = CacheAside(db)
        self.assertNotIn("k", c.cache)
        self.assertEqual(c.read("k"), "v")
        self.assertIn("k", c.cache)

    def test_write_through_hits_db_every_time(self):
        db = Store()
        c = WriteThrough(db)
        c.write("k", "1")
        c.write("k", "2")
        self.assertEqual(db.writes, 2)

    def test_write_back_batches(self):
        db = Store()
        c = WriteBack(db)
        c.write("k", "1")
        c.write("k", "2")
        self.assertEqual(db.writes, 0)
        c.flush()
        self.assertEqual((db.writes, db.data["k"]), (1, "2"))


if __name__ == "__main__":
    unittest.main()
