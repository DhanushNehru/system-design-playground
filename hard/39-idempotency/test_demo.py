import unittest
from demo import PaymentService


class IdempotencyTest(unittest.TestCase):
    def test_same_key_charges_once(self):
        s = PaymentService()
        first = s.pay("k", 30)
        second = s.pay("k", 30)
        self.assertEqual(first, second)
        self.assertEqual(s.balance, 70)

    def test_different_keys_charge_separately(self):
        s = PaymentService()
        s.pay("a", 10)
        s.pay("b", 10)
        self.assertEqual(s.balance, 80)


if __name__ == "__main__":
    unittest.main()
