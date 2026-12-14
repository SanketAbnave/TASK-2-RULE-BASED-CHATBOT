# RuleBot: Rule-Based Chatbot

A conversational command-line chatbot built with pattern-matching rules in Python.
Needs Python 3.8+ and no external libraries.

## Run
    python chatbot.py            # chat
    python chatbot.py --debug    # show detected intent and score
    python -m unittest -v        # run tests

## Features
- Intent recognition using keyword mapping and regex phrases
- 4 topics: Python, Data Science, Careers, Fun (plus small talk)
- Rotating fallback responses
- Typo correction with `difflib` (e.g. "pythn" -> "python")
- Remembers your name and the last topic ("tell me more")

## Files
| File | Purpose |
|---|---|
| `intents.py` | Knowledge base: keywords, patterns, responses, fallbacks |
| `chatbot.py` | Engine: normalize, score, pick intent, reply |
| `test_chatbot.py` | Unit tests |

## How it works
1. **Normalize**: lowercase, strip punctuation, expand shortcuts, fix typos.
2. **Check state rules**: name introduction, then follow-up phrases.
3. **Score** each intent: regex phrase = 3 points, keyword = 1 point.
4. **Select** the highest score. Real topics override small talk; priority breaks ties.
5. **Reply**, or use a fallback if nothing scored.

## Sample chat
    You: my name is Asha
    RuleBot: Nice to meet you, Asha!
    You: what is a sql join?
    RuleBot: Core SQL: SELECT, WHERE, GROUP BY, HAVING, ORDER BY and JOIN.
    You: tell me more
    RuleBot: INNER JOIN keeps matching rows only. LEFT JOIN keeps every row from the left table.

## Add a new intent
Add to `INTENTS` in `intents.py`:

    Intent("sports", keywords=("cricket", "football"),
           responses=("Which team do you support?",)),

## Limitations
- No real language understanding: it only matches words and patterns.
- Negation is ignored ("no jokes please" still tells a joke).
- Replies are fixed and chosen by topic, not by the exact question.

## Possible improvements
TF-IDF or ML intent classifier, a web UI with Flask, intents stored in JSON.
