"""Knowledge base: every intent the bot understands.

To teach the bot something new, add an Intent here. The engine needs no changes.
"""

from dataclasses import dataclass

# Priority breaks score ties. SOCIAL intents are also ignored whenever a
# real topic matches, so "hi, help me with my resume" answers about resumes.
SOCIAL, GENERAL, SPECIFIC = 0, 1, 2


@dataclass(frozen=True)
class Intent:
    name: str
    responses: tuple
    keywords: tuple = ()   # single words, 1 point each
    patterns: tuple = ()   # regex phrases, 3 points each
    priority: int = SPECIFIC


INTENTS = (
    # ---------------- Small talk ----------------
    Intent(
        "greeting",
        keywords=("hi", "hello", "hey", "namaste"),
        patterns=(r"\bgood (morning|afternoon|evening)\b",),
        responses=("Hello{user}! What would you like to talk about?",
                   "Hey{user}! Ask me about Python, data science, careers, or ask for a joke."),
        priority=SOCIAL,
    ),
    Intent(
        "how_are_you",
        patterns=(r"\bhow are (you|u)\b", r"\bhow('s| is) it going\b"),
        responses=("I'm just a set of rules, but all of them are working. How can I help?",),
        priority=SOCIAL,
    ),
    Intent(
        "bot_identity",
        patterns=(r"\bwho are you\b", r"\bwhat('s| is) your name\b", r"\bare you (a )?(bot|human|robot)\b"),
        responses=("I'm RuleBot, a pattern-matching chatbot written in Python.",),
        priority=SOCIAL,
    ),
    Intent(
        "ask_name",
        patterns=(r"\bwhat('s| is) my name\b", r"\bdo you (know|remember) my name\b"),
        responses=("",),  # built dynamically by the engine
        priority=SPECIFIC,
    ),
    Intent(
        "thanks",
        keywords=("thanks", "thx"),
        patterns=(r"\bthank (you|u)\b",),
        responses=("You're welcome{user}!", "Happy to help{user}."),
        priority=SOCIAL,
    ),
    Intent(
        "help",
        keywords=("help", "menu", "topics"),
        patterns=(r"\bwhat can (you|u) do\b",),
        responses=("I can chat about:\n"
                   "  1. Python (lists, loops, functions)\n"
                   "  2. Data Science (machine learning, SQL, statistics)\n"
                   "  3. Careers (resume, interviews)\n"
                   "  4. Fun (jokes, facts)\n"
                   "Say 'tell me more' to continue a topic, or 'bye' to leave.",),
        priority=SOCIAL,
    ),
    Intent(
        "goodbye",
        # Anchored to the whole message so "how do I exit a loop" does not quit.
        patterns=(r"^(ok(ay)? )?(bye|goodbye|good bye|exit|quit|see you|see ya)( bye| later| soon)?$",),
        responses=("Goodbye{user}! Have a great day.",),
        priority=SPECIFIC,
    ),

    # ---------------- Topic 1: Python ----------------
    Intent(
        "python_general",
        keywords=("python", "code", "coding", "programming"),
        responses=("Python is a readable, general-purpose language. Ask me about lists, loops or functions.",
                   "A good way to learn Python: basics, then data structures, then small projects."),
        priority=GENERAL,
    ),
    Intent(
        "python_list",
        keywords=("list", "tuple"),
        patterns=(r"\blist comprehension\b",),
        responses=("A list is mutable: nums = [1, 2, 3]. A tuple is immutable: point = (4, 5).",
                   "List comprehension: squares = [x * x for x in range(5)]"),
    ),
    Intent(
        "python_loop",
        keywords=("loop", "iterate", "iteration"),
        patterns=(r"\b(for|while) loops?\b",),
        responses=("Use 'for' to walk through a sequence and 'while' to repeat until a condition is false.",
                   "Use 'break' to exit a loop early and 'continue' to skip to the next pass."),
    ),
    Intent(
        "python_function",
        keywords=("function", "lambda"),
        patterns=(r"\bdefine a function\b",),
        responses=("Define a function with def:\n  def greet(name):\n      return f'Hi {name}'",
                   "A lambda is a one-expression function: double = lambda x: x * 2"),
    ),

    # ---------------- Topic 2: Data Science ----------------
    Intent(
        "ds_general",
        keywords=("data", "analytics", "analyst", "dashboard"),
        patterns=(r"\bdata (science|analysis|analytics)\b",),
        responses=("Data science combines statistics, programming and domain knowledge. "
                   "Ask me about machine learning, SQL or statistics.",
                   "A typical workflow: collect, clean, explore, model, then communicate results."),
        priority=GENERAL,
    ),
    Intent(
        "ds_ml",
        keywords=("ml", "model", "regression", "classification", "overfitting"),
        patterns=(r"\bmachine learning\b",),
        responses=("Machine learning finds patterns in data. Supervised learning uses labels; unsupervised does not.",
                   "Overfitting means a model memorises training data and does poorly on new data. "
                   "Cross-validation helps you detect it."),
    ),
    Intent(
        "ds_sql",
        keywords=("sql", "query", "join", "database"),
        responses=("Core SQL: SELECT, WHERE, GROUP BY, HAVING, ORDER BY and JOIN.",
                   "INNER JOIN keeps matching rows only. LEFT JOIN keeps every row from the left table."),
    ),
    Intent(
        "ds_stats",
        keywords=("statistics", "stats", "mean", "median", "probability"),
        patterns=(r"\bstandard deviation\b",),
        responses=("The mean is the average; the median is the middle value and resists outliers better.",
                   "Standard deviation measures how spread out values are around the mean."),
        priority=SPECIFIC,
    ),

    # ---------------- Topic 3: Careers ----------------
    Intent(
        "career_general",
        keywords=("career", "job", "placement", "internship", "fresher", "hiring"),
        responses=("For entry-level roles, build 2-3 solid projects and apply consistently. "
                   "Ask me about resumes or interviews.",
                   "Referrals and a tidy GitHub profile can help your application stand out."),
        priority=GENERAL,
    ),
    Intent(
        "career_resume",
        keywords=("resume", "cv"),
        patterns=(r"\bcover letter\b",),
        responses=("Keep a fresher resume to one page: summary, skills, projects, experience, education.",
                   "Start bullets with action verbs and add numbers where you honestly can."),
    ),
    Intent(
        "career_interview",
        keywords=("interview",),
        patterns=(r"\btell me about yourself\b", r"\bhr round\b"),
        responses=("Prepare a 60-second introduction and be ready to explain every project on your resume.",
                   "Use STAR for behavioural questions: Situation, Task, Action, Result."),
    ),

    # ---------------- Topic 4: Fun ----------------
    Intent(
        "fun_joke",
        keywords=("joke", "funny", "laugh"),
        responses=("Why do programmers prefer dark mode? Because light attracts bugs.",
                   "There are 10 kinds of people: those who understand binary and those who don't.",
                   "A SQL query walks into a bar, goes up to two tables and asks: 'May I join you?'"),
    ),
    Intent(
        "fun_fact",
        keywords=("fact", "trivia"),
        responses=("Python is named after Monty Python, not the snake.",
                   "In 1947, engineers taped a real moth into a logbook as a computer 'bug'."),
    ),
)

# Phrases that mean "continue with whatever we were just discussing".
FOLLOW_UP = r"^(tell me more|more|another( one)?|one more|continue|go on|and)( please)?$"

FALLBACKS = (
    "Sorry, I didn't understand that. Type 'help' to see what I know.",
    "I'm not sure about that yet. Try asking about Python, data science, careers or a joke.",
    "Could you rephrase that? For example: 'What is a SQL join?'",
)
