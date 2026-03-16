# policy_engine.py

import time

from injection_detector import detect_injection
from presidio_setup import detect_pii, mask_pii

THRESHOLD = 0.6


def process_input(text):

    start_time = time.time()

    injection_score = detect_injection(text)

    # BLOCK condition
    if injection_score > THRESHOLD:

        end_time = time.time()

        return {
            "decision": "BLOCK",
            "reason": "Prompt Injection Detected",
            "injection_score": injection_score,
            "latency_ms": (end_time - start_time) * 1000
        }

    pii_entities = detect_pii(text)

    # MASK condition
    if len(pii_entities) > 0:

        masked_text = mask_pii(text)

        end_time = time.time()

        return {
            "decision": "MASK",
            "masked_output": masked_text,
            "entities_detected": len(pii_entities),
            "latency_ms": (end_time - start_time) * 1000
        }

    # ALLOW condition
    end_time = time.time()

    return {
        "decision": "ALLOW",
        "output": text,
        "latency_ms": (end_time - start_time) * 1000
    }