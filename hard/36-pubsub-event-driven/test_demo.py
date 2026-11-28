import unittest
from demo import Broker


class BrokerTest(unittest.TestCase):
    def test_all_subscribers_get_message(self):
        b, got = Broker(), []
        b.subscribe("t", lambda m: got.append(("one", m)))
        b.subscribe("t", lambda m: got.append(("two", m)))
        self.assertEqual(b.publish("t", "hi"), 2)
        self.assertEqual(got, [("one", "hi"), ("two", "hi")])

    def test_other_topics_do_not_receive(self):
        b, got = Broker(), []
        b.subscribe("a", got.append)
        b.publish("b", "x")
        self.assertEqual(got, [])

    def test_no_subscribers_is_fine(self):
        self.assertEqual(Broker().publish("none", "x"), 0)


if __name__ == "__main__":
    unittest.main()
