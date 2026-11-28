import unittest
from demo import Queue, run_worker


class QueueTest(unittest.TestCase):
    def test_fifo(self):
        q = Queue()
        q.send("a")
        q.send("b")
        self.assertEqual((q.receive(), q.receive()), ("a", "b"))

    def test_worker_drains(self):
        q = Queue()
        for i in range(3):
            q.send(str(i))
        seen = []
        self.assertEqual(run_worker(q, seen.append), 3)
        self.assertEqual(seen, ["0", "1", "2"])
        self.assertEqual(len(q), 0)


if __name__ == "__main__":
    unittest.main()
