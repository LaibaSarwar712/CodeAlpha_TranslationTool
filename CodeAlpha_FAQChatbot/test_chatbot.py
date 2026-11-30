import unittest
import nltk

# Keep tests deterministic and avoid downloading the NLTK corpus in CI.
nltk.download = lambda *args, **kwargs: False

from chatbot import FAQBot


class FAQBotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bot = FAQBot("faqs.json")

    def test_opd_question_returns_opening_hours(self):
        result = self.bot.ask("What are the OPD timings?")
        self.assertIn("Monday to Saturday", result["answer"])
        self.assertIsNotNone(result["matched"])

    def test_emergency_question_returns_24_hour_answer(self):
        result = self.bot.ask("Is the emergency department open 24 hours?")
        self.assertIn("24 hours", result["answer"])

    def test_greeting_returns_welcome(self):
        result = self.bot.ask("hello")
        self.assertIn("Welcome", result["answer"])

    def test_unrelated_question_uses_fallback(self):
        result = self.bot.ask("How do I repair an airplane engine?")
        self.assertIsNone(result["matched"])
        self.assertIn("could not find an answer", result["answer"].lower())


if __name__ == "__main__":
    unittest.main()
