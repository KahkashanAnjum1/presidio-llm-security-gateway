# presidio_setup.py

from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine
from presidio_analyzer import PatternRecognizer, Pattern
from presidio_analyzer import RecognizerResult

# Initialize engines
analyzer = AnalyzerEngine()
anonymizer = AnonymizerEngine()

# ---------------------------------------------------
# 1️⃣ CUSTOM RECOGNIZER – API KEY
# ---------------------------------------------------

api_pattern = Pattern(
    name="api_key_pattern",
    regex=r"sk-[A-Za-z0-9]{10,}",
    score=0.85
)

api_recognizer = PatternRecognizer(
    supported_entity="API_KEY",
    patterns=[api_pattern]
)

analyzer.registry.add_recognizer(api_recognizer)


# ---------------------------------------------------
# 2️⃣ CUSTOM RECOGNIZER – INTERNAL EMPLOYEE ID
# ---------------------------------------------------

employee_pattern = Pattern(
    name="employee_id_pattern",
    regex=r"EMP-\d{4}",
    score=0.8
)

employee_recognizer = PatternRecognizer(
    supported_entity="EMPLOYEE_ID",
    patterns=[employee_pattern]
)

analyzer.registry.add_recognizer(employee_recognizer)


# ---------------------------------------------------
# 3️⃣ CONTEXT-AWARE SCORING
# ---------------------------------------------------

context_words = [
    "call",
    "contact",
    "phone",
    "email",
    "credit card",
    "my number",
    "my email"
]


# ---------------------------------------------------
# PII DETECTION FUNCTION
# ---------------------------------------------------

def detect_pii(text):

    results = analyzer.analyze(
        text=text,
        language="en"
    )

    # Context-aware score boosting
    for r in results:
        for word in context_words:
            if word in text.lower():
                r.score = min(r.score + 0.1, 1.0)

    # ---------------------------------------------------
    # 4️⃣ CONFIDENCE CALIBRATION
    # ---------------------------------------------------

    calibrated_results = []

    for r in results:

        if r.entity_type == "PHONE_NUMBER":
            r.score = min(r.score + 0.05, 1)

        if r.entity_type == "EMAIL_ADDRESS":
            r.score = min(r.score + 0.05, 1)

        calibrated_results.append(r)

    # ---------------------------------------------------
    # 5️⃣ COMPOSITE ENTITY DETECTION
    # Example: Name + Phone
    # ---------------------------------------------------

    entity_types = [r.entity_type for r in calibrated_results]

    if "PERSON" in entity_types and "PHONE_NUMBER" in entity_types:

        composite = RecognizerResult(
            entity_type="PERSON_PHONE_COMPOSITE",
            start=0,
            end=len(text),
            score=0.95
        )

        calibrated_results.append(composite)

    return calibrated_results


# ---------------------------------------------------
# MASKING FUNCTION
# ---------------------------------------------------

def mask_pii(text):

    results = detect_pii(text)

    anonymized = anonymizer.anonymize(
        text=text,
        analyzer_results=results
    )

    return anonymized.text