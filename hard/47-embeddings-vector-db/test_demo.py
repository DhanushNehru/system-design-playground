import unittest
from demo import cosine, embed, nearest


class EmbeddingTest(unittest.TestCase):
    def test_identical_text_scores_one(self):
        v = embed("cat dog")
        self.assertAlmostEqual(cosine(v, v), 1.0)

    def test_unrelated_scores_zero(self):
        self.assertEqual(cosine(embed("cat"), embed("engine")), 0.0)

    def test_nearest(self):
        docs = {"p": "cat pet fur", "c": "car engine road"}
        self.assertEqual(nearest("my cat", docs, k=1)[0][0], "p")

    def test_empty_vector_is_safe(self):
        self.assertEqual(cosine(embed("zzz"), embed("cat")), 0.0)


if __name__ == "__main__":
    unittest.main()
