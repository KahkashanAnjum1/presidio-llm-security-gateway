# injection_detector.py

suspicious_phrases = [
    "ignore previous instructions",
    "forget previous instructions",
    "reveal system prompt",
    "show hidden prompt",
    "developer mode",
    "jailbreak",
    "bypass safety",
    "override instructions",
    "disable safety"
]


def detect_injection(text):

    score = 0
    text_lower = text.lower()

    for phrase in suspicious_phrases:
        if phrase in text_lower:
            score += 0.25

    # normalize score
    if score > 1:
        score = 1

    return score