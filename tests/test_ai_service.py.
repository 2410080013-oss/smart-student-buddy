
import unittest
from unittest.mock import patch

from src import ai_service


class TestAIService(unittest.TestCase):

    def test_empty_question(self):
        result = ai_service.ask_gemini("")
        self.assertEqual(result, "Please enter a question.")

    def test_missing_api_key(self):
        with patch.object(ai_service, "GEMINI_API_KEY", ""):
            with self.assertRaises(ValueError):
                ai_service.ask_gemini("Explain Python")


if __name__ == "__main__":
    unittest.main()
