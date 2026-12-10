
import unittest

from retrieval_service import search_chunks


class TestRetrieval(unittest.TestCase):

    # Test 1: Valid question
    def test_valid_question(self):

        results = search_chunks(
            "How does the system classify user emotions?",
            top_k=3
        )

        self.assertGreaterEqual(len(results), 1)
        self.assertLessEqual(len(results), 3)

        for result in results:
            self.assertIn("chunk_id", result)
            self.assertIn("source_pages", result)
            self.assertIn("similarity_score", result)
            self.assertIn("text", result)

        print("\nValid question test passed!")


    # Test 2: Empty question
    def test_empty_question(self):

        with self.assertRaises(ValueError):
            search_chunks("")

        print("Empty question test passed!")


    # Test 3: Invalid top_k
    def test_invalid_top_k(self):

        with self.assertRaises(ValueError):
            search_chunks("What is AI?", top_k=0)

        print("Invalid top_k test passed!")


    # Test 4: More results requested than available
    def test_large_top_k(self):

        results = search_chunks(
            "What is AI?",
            top_k=100
        )

        self.assertGreater(len(results), 0)
        self.assertLessEqual(len(results), 100)

        print("Large top_k test passed!")


if __name__ == "__main__":
    unittest.main()
