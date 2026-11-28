import unittest
from demo import Ring, h


class RingTest(unittest.TestCase):
    def test_stable(self):
        r = Ring(["A", "B"])
        self.assertEqual(r.node_for("x"), r.node_for("x"))

    def test_adding_node_moves_few_keys(self):
        keys = [f"k{i}" for i in range(5000)]
        r = Ring(["A", "B", "C", "D"])
        before = {k: r.node_for(k) for k in keys}
        r.add("E")
        moved = sum(1 for k in keys if r.node_for(k) != before[k])
        self.assertLess(moved / len(keys), 0.35)

    def test_moved_keys_go_to_new_node(self):
        keys = [f"k{i}" for i in range(2000)]
        r = Ring(["A", "B", "C"])
        before = {k: r.node_for(k) for k in keys}
        r.add("D")
        for k in keys:
            if r.node_for(k) != before[k]:
                self.assertEqual(r.node_for(k), "D")


if __name__ == "__main__":
    unittest.main()
