"""Run with:  python -m unittest -v"""

import unittest

from chatbot import ChatBot, detect_intent, normalize
from intents import FALLBACKS


def intent_of(message):
    intent, _ = detect_intent(normalize(message))
    return intent.name if intent else None


class IntentTests(unittest.TestCase):
    def test_topics(self):
        cases = {
            "What is a Python list?": "python_list",
            "how do for loops work": "python_loop",
            "explain machine learning": "ds_ml",
            "What's a SQL join?": "ds_sql",
            "tips for my resume": "career_resume",
            "I have interviews next week": "career_interview",
            "tell me a joke": "fun_joke",
        }
        for message, expected in cases.items():
            with self.subTest(message=message):
                self.assertEqual(intent_of(message), expected)

    def test_typos_are_corrected(self):
        self.assertEqual(intent_of("pythn"), "python_general")
        self.assertEqual(intent_of("interveiw tips"), "career_interview")

    def test_topic_beats_small_talk(self):
        self.assertEqual(intent_of("hi, help me with my resume"), "career_resume")

    def test_whole_words_only(self):
        self.assertIsNone(intent_of("this thing"))  # must not match "hi"


class ConversationTests(unittest.TestCase):
    def setUp(self):
        self.bot = ChatBot()

    def test_fallbacks_rotate(self):
        self.assertEqual(self.bot.respond("qwerty zzz"), FALLBACKS[0])
        self.assertEqual(self.bot.respond("blorp"), FALLBACKS[1])

    def test_remembers_name(self):
        self.bot.respond("My name is Asha")
        self.assertIn("Asha", self.bot.respond("what is my name?"))

    def test_follow_up(self):
        first = self.bot.respond("tell me a joke")
        second = self.bot.respond("another one")
        self.assertNotEqual(first, second)

    def test_exit_only_on_goodbye(self):
        self.bot.respond("how do I exit a loop in python")
        self.assertFalse(self.bot.finished)
        self.bot.respond("Bye!")
        self.assertTrue(self.bot.finished)

    def test_code_sample_not_overwritten_by_user_name(self):
        self.bot.respond("my name is Asha")
        self.assertIn("{name}", self.bot.respond("define a function"))

    def test_empty_input(self):
        self.assertIn("type something", self.bot.respond("  ?? "))


if __name__ == "__main__":
    unittest.main()
