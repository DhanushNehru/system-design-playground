import unittest
from demo import answer, retrieve


class RagTest(unittest.TestCase):
    def test_retrieves_relevant_passage(self):
        passage, _ = retrieve("what about refunds", ["Refunds in 30 days.", "Shipping is slow."])
        self.assertIn("Refunds", passage)

    def test_answer_uses_retrieved_text(self):
        self.assertIn("30 days", answer("refunds policy?"))

    def test_unknown_question_admits_it(self):
        self.assertIn("don't know", answer("quantum xylophone"))


if __name__ == "__main__":
    unittest.main()
