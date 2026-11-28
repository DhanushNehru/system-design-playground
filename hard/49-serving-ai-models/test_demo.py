import unittest
from demo import check_limit, count_tokens, serve_batched, serve_one_by_one, stream


class ServingTest(unittest.TestCase):
    def test_batching_is_cheaper(self):
        prompts = ["x"] * 8
        self.assertLess(serve_batched(prompts, 4), serve_one_by_one(prompts))

    def test_partial_batch_rounds_up(self):
        self.assertEqual(serve_batched(["x"] * 5, 4), 200)

    def test_limit(self):
        with self.assertRaises(ValueError):
            check_limit("w " * 50)
        self.assertEqual(count_tokens(check_limit("hello world")), 2)

    def test_stream_yields_words(self):
        self.assertEqual("".join(stream("a b c")), "a b c ")


if __name__ == "__main__":
    unittest.main()
