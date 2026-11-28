import unittest
from demo import Cluster


class ElectionTest(unittest.TestCase):
    def test_lowest_alive_leads(self):
        c = Cluster([1, 2, 3])
        self.assertEqual(c.leader(), 1)

    def test_failover_when_leader_silent(self):
        c = Cluster([1, 2, 3], timeout=2)
        for _ in range(4):
            c.tick()
            c.heartbeat(2)
            c.heartbeat(3)
        self.assertEqual(c.leader(), 2)

    def test_no_nodes_alive(self):
        c = Cluster([1], timeout=1)
        for _ in range(5):
            c.tick()
        self.assertIsNone(c.leader())


if __name__ == "__main__":
    unittest.main()
