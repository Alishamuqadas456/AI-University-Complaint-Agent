

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import Pipeline

from data import get_training_data
from triage import contains_word


KEYWORD_RULES = [
    ("Security", [
        "harass", "harassed", "harassing", "harassment", "threat", "threats",
        "threaten", "threatened", "threatening", "stolen", "stole", "steal",
        "theft", "thefts", "thief", "thieves", "bully", "bullied", "bullying",
        "assault", "assaulted", "stalker", "stalking", "weapon", "robbery",
        "intruder", "trespassing", "suspicious", "unsafe",
    ]),
    ("IT", ["wifi", "internet", "password", "vpn", "lms"]),
    ("Transport", ["bus", "buses", "shuttle"]),
    ("Facilities", ["ac", "conditioner", "washroom", "washrooms", "toilet",
                    "toilets", "leakage", "garbage", "sewage", "plumbing"]),
]

CONFIDENCE_WARNING = 0.40   # below this the model is "not sure"


def _normalise(text):
    """Lower-case and unify spellings such as 'Wi-Fi' -> 'wifi'."""
    text = text.lower()
    return text.replace("wi-fi", "wifi").replace("wi fi", "wifi")


def apply_rules(text):
    """Return the department chosen by a keyword rule, or None."""
    cleaned = _normalise(text)
    for department, words in KEYWORD_RULES:
        if any(contains_word(cleaned, w) for w in words):
            return department
    return None


def build_pipeline():
    return Pipeline([
        ("tfidf", TfidfVectorizer(lowercase=True, stop_words="english",
                                  sublinear_tf=True)),
        ("clf", LogisticRegression(C=10, max_iter=2000)),
    ])


def train_model():
   
    texts, labels = get_training_data()

    x_train, x_test, y_train, y_test = train_test_split(
        texts, labels, test_size=0.25, random_state=42, stratify=labels
    )

    evaluation_model = build_pipeline()
    evaluation_model.fit(x_train, y_train)
    predictions = evaluation_model.predict(x_test)

    metrics = {
        "train_size": len(x_train),
        "test_size": len(x_test),
        "accuracy": accuracy_score(y_test, predictions),
        "report": classification_report(y_test, predictions, zero_division=0),
       
        "cv_accuracy": cross_val_score(build_pipeline(), texts, labels,
                                       cv=5).mean(),
    }

    final_model = build_pipeline()
    final_model.fit(texts, labels)
    return final_model, metrics


def predict_department(model, text):
    
    rule_department = apply_rules(text)
    if rule_department is not None:
        return rule_department, "rule", 1.0

    probabilities = model.predict_proba([text])[0]
    best = probabilities.argmax()
    return model.classes_[best], "model", float(probabilities[best])
