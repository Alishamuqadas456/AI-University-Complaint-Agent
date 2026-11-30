import re
from difflib import SequenceMatcher
URGENCY_KEYWORDS = {
    5: [
        "harass", "harassed", "harassing", "harassment", "assault",
        "assaulted", "threat", "threats", "threaten", "threatened",
        "threatening", "fire", "spark", "sparks", "sparking", "shock",
        "injured", "hurt", "emergency", "weapon", "gun", "stalking",
        "unsafe", "drugs",
    ],
    4: [
        "stolen", "theft", "thief", "robbery", "fight", "fighting",
        "bullied", "bullying", "leak", "leaks", "leakage", "flood",
        "flooding", "crashed", "deadline", "intruder", "unauthorized",
        "suspicious", "broke",
    ],
    3: [
        "not working", "broken", "failed", "fails", "cannot", "unable",
        "no water", "no internet", "cancelled", "wrong", "delayed",
        "missing", "out of order", "locked",
    ],
    1: [
        "suggest", "suggestion", "request", "please add", "would like",
        "improve", "should include",
    ],
}

DEFAULT_URGENCY = 2   

SERVICE_TIME_MINUTES = {
    "IT": 30,
    "Facilities": 90,
    "Security": 45,
    "Academics": 60,
    "Transport": 40,
}

PRIORITY_WEIGHT = {1: 1, 2: 2, 3: 4, 4: 7, 5: 10}
FUZZY_WORDS = {
    "harass", "harassed", "harassing", "harassment",
    "threaten", "threatened", "threatening", "stolen",
}
NOT_TYPOS = {"harness", "harnessed", "thread", "threads", "stolon"}

def contains_word(text, word):
    if re.search(r"\b" + re.escape(word) + r"\b", text):
        return True
    if word not in FUZZY_WORDS:
        return False
    for token in re.findall(r"[a-z]+", text):
        if (token not in NOT_TYPOS
                and len(token) >= 5 and token[0] == word[0]
                and abs(len(token) - len(word)) <= 2
                and SequenceMatcher(None, token, word).ratio() >= 0.75):
            return True
    return False


def estimate_urgency(text):
   
    lowered = text.lower()
    for level in (5, 4, 3):
        if any(contains_word(lowered, word) for word in URGENCY_KEYWORDS[level]):
            return level
    if any(contains_word(lowered, word) for word in URGENCY_KEYWORDS[1]):
        return 1
    return DEFAULT_URGENCY


def estimate_service_time(department):
   
    return SERVICE_TIME_MINUTES.get(department, 60)


def priority_score(urgency):
  
    return PRIORITY_WEIGHT[urgency]
