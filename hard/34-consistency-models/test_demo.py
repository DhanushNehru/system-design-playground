import unittest
from demo import Cluster


class ConsistencyTest(unittest.TestCase):
    def test_follower_is_stale_then_catches_up(self):
        c = Cluster(lag=2)
        c.write("k", "v")
        self.assertIsNone(c.follower.data.get("k"))
        c.tick()
        self.assertIsNone(c.follower.data.get("k"))
        c.tick()
        self.assertEqual(c.follower.data.get("k"), "v")

    def test_leader_is_immediately_up_to_date(self):
        c = Cluster(lag=5)
        c.write("k", "v")
        self.assertEqual(c.leader.data["k"], "v")


if __name__ == "__main__":
    unittest.main()
