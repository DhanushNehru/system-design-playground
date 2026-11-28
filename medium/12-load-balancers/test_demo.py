import unittest
from demo import LoadBalancer, Server


class LoadBalancerTest(unittest.TestCase):
    def test_spreads_evenly(self):
        servers = [Server("A"), Server("B")]
        lb = LoadBalancer(servers)
        for i in range(10):
            lb.route(i)
        self.assertEqual([s.served for s in servers], [5, 5])

    def test_skips_unhealthy(self):
        servers = [Server("A"), Server("B")]
        servers[0].healthy = False
        lb = LoadBalancer(servers)
        for i in range(4):
            lb.route(i)
        self.assertEqual(servers[0].served, 0)
        self.assertEqual(servers[1].served, 4)

    def test_all_down(self):
        s = Server("A")
        s.healthy = False
        with self.assertRaises(RuntimeError):
            LoadBalancer([s]).route(1)


if __name__ == "__main__":
    unittest.main()
