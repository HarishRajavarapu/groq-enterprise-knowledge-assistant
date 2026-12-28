import unittest

from tools.calculator import calculate
from tools.knowledge_search import knowledge_search


class TestCalculator(unittest.TestCase):

    def test_addition_and_multiplication(self):
        result = calculate("250 * 4 + 150")
        self.assertEqual(result["result"], 1150)

    def test_division(self):
        result = calculate("100 / 4")
        self.assertEqual(result["result"], 25)

    def test_invalid_expression(self):
        result = calculate("import os")
        self.assertFalse(result["success"])


class TestKnowledgeSearch(unittest.TestCase):

    def test_work_from_home_search(self):
        result = knowledge_search("work from home policy")
        self.assertTrue(result["success"])
        self.assertGreater(len(result["results"]), 0)

    def test_empty_query(self):
        result = knowledge_search("")
        self.assertFalse(result["success"])


if __name__ == "__main__":
    unittest.main()