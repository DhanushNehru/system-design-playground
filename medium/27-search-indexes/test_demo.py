import unittest
from demo import build_index, search, tokenize


class SearchTest(unittest.TestCase):
    def setUp(self):
        self.index = build_index({1: "red apple", 2: "green apple", 3: "red car"})

    def test_single_word(self):
        self.assertEqual(search(self.index, "apple"), [1, 2])

    def test_all_words_must_match(self):
        self.assertEqual(search(self.index, "red apple"), [1])

    def test_unknown_word(self):
        self.assertEqual(search(self.index, "banana"), [])

    def test_stop_words_dropped(self):
        self.assertEqual(tokenize("The Cat"), ["cat"])


if __name__ == "__main__":
    unittest.main()
