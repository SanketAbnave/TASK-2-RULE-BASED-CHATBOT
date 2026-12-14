"""RuleBot: a rule-based chatbot using regex and keyword mapping.

Run:  python chatbot.py            (chat)
      python chatbot.py --debug    (also show detected intent and score)
"""

import difflib
import re
import sys
from itertools import count

from intents import FALLBACKS, FOLLOW_UP, INTENTS, SOCIAL

# Words long enough to be safely spell-corrected.
VOCABULARY = sorted({k for i in INTENTS for k in i.keywords if len(k) >= 5})

CONTRACTIONS = {"whats": "what is", "what's": "what is", "hows": "how is",
                "how's": "how is", "pls": "please", "plz": "please"}

NAME_PATTERN = re.compile(r"\b(?:my name is|call me)\s+([a-z]+)")


def normalize(text):
    """Lowercase, drop punctuation, expand shortcuts and fix small typos."""
    text = text.lower().replace("\u2019", "'")
    text = re.sub(r"[^a-z0-9'\s]", " ", text)
    words = []
    for word in text.split():
        word = CONTRACTIONS.get(word, word)
        singular = word[:-1] if word.endswith("s") else word
        if len(word) >= 5 and word not in VOCABULARY and singular not in VOCABULARY:
            close = difflib.get_close_matches(word, VOCABULARY, n=1, cutoff=0.84)
            if close:
                word = close[0]
        words.append(word)
    return " ".join(words)


def score(intent, text):
    """3 points per matching phrase pattern, 1 point per matching keyword."""
    points = 3 * sum(bool(re.search(p, text)) for p in intent.patterns)
    points += sum(bool(re.search(rf"\b{re.escape(k)}(?:s|es)?\b", text))
                  for k in intent.keywords)
    return points


def detect_intent(text):
    """Return (best_intent, score) for normalized text, or (None, 0)."""
    matches = [(score(i, text), i.priority, i) for i in INTENTS]
    matches = [m for m in matches if m[0] > 0]
    if not matches:
        return None, 0
    topical = [m for m in matches if m[1] != SOCIAL]
    best = max(topical or matches, key=lambda m: (m[0], m[1]))
    return best[2], best[0]


class ChatBot:
    """Holds conversation state: user name, last topic, reply rotation."""

    def __init__(self):
        self.user_name = None
        self.last_intent = None
        self.last_debug = ""
        self.finished = False
        self._counters = {}

    def _next(self, key, options):
        """Cycle through options so the bot does not repeat itself at once."""
        counter = self._counters.setdefault(key, count())
        return options[next(counter) % len(options)]

    def _fill(self, reply):
        name = f", {self.user_name}" if self.user_name else ""
        return reply.replace("{user}", name)

    def respond(self, message):
        text = normalize(message)
        self.last_debug = "intent=none score=0"
        if not text:
            return "Please type something. 'help' shows the topics."

        # Read the name from the raw message so typo correction can't alter it.
        name_match = NAME_PATTERN.search(message.lower())
        if name_match:
            self.user_name = name_match.group(1).capitalize()
            self.last_debug = "intent=set_name"
            return f"Nice to meet you, {self.user_name}!"

        if re.search(FOLLOW_UP, text):
            if self.last_intent:
                self.last_debug = f"intent={self.last_intent.name} (follow-up)"
                return self._fill(self._next(self.last_intent.name, self.last_intent.responses))
            return "More about what? Type 'help' to pick a topic."

        intent, points = detect_intent(text)
        if intent is None:
            return self._next("fallback", FALLBACKS)

        self.last_debug = f"intent={intent.name} score={points}"
        if intent.name == "ask_name":
            if self.user_name:
                return f"Your name is {self.user_name}."
            return "You haven't told me yet. Say 'my name is ...'."
        if intent.name == "goodbye":
            self.finished = True
        if intent.priority != SOCIAL and intent.name != "goodbye":
            self.last_intent = intent
        return self._fill(self._next(intent.name, intent.responses))


def main():
    debug = "--debug" in sys.argv
    bot = ChatBot()
    print("RuleBot: Hi! Type 'help' to see topics or 'bye' to quit.")
    while not bot.finished:
        try:
            message = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print("\nRuleBot: Goodbye!")
            break
        print("RuleBot:", bot.respond(message))
        if debug:
            print(f"   [{bot.last_debug}]")


if __name__ == "__main__":
    main()
