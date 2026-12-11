"""
PII Filter — Detects and redacts Personally Identifiable Information using Presidio.
"""

try:
    from presidio_analyzer import AnalyzerEngine
    from presidio_anonymizer import AnonymizerEngine
    PRESIDIO_AVAILABLE = True
except ImportError:
    PRESIDIO_AVAILABLE = False


# Singleton instances (lazy init)
_analyzer = None
_anonymizer = None


def _get_engines():
    """Lazy-initialize Presidio engines."""
    global _analyzer, _anonymizer
    if _analyzer is None:
        _analyzer = AnalyzerEngine()
        _anonymizer = AnonymizerEngine()
    return _analyzer, _anonymizer


# PII entity types to detect
PII_ENTITIES = [
    "PERSON",
    "EMAIL_ADDRESS",
    "PHONE_NUMBER",
    "CREDIT_CARD",
    "IBAN_CODE",
    "IP_ADDRESS",
    "US_SSN",
    "LOCATION",
    "DATE_TIME",
]


def detect_pii(text: str, language: str = "en") -> list[dict]:
    """
    Detect PII entities in text.
    Returns list of detected entities with type, start, end, and score.
    """
    if not PRESIDIO_AVAILABLE:
        return []

    analyzer, _ = _get_engines()
    results = analyzer.analyze(
        text=text,
        entities=PII_ENTITIES,
        language=language,
    )

    return [
        {
            "type": r.entity_type,
            "start": r.start,
            "end": r.end,
            "score": round(r.score, 2),
            "text": text[r.start : r.end],
        }
        for r in results
    ]


def redact_pii(text: str, language: str = "en") -> dict:
    """
    Detect and redact PII from text.
    Returns dict with:
        - redacted_text: str (text with PII replaced by <TYPE> tags)
        - pii_found: list of detected entities
        - has_pii: bool
    """
    if not PRESIDIO_AVAILABLE:
        return redact_pii_regex(text)

    analyzer, anonymizer = _get_engines()
    results = analyzer.analyze(
        text=text,
        entities=PII_ENTITIES,
        language=language,
    )

    if not results:
        return {
            "redacted_text": text,
            "pii_found": [],
            "has_pii": False,
        }

    anonymized = anonymizer.anonymize(text=text, analyzer_results=results)

    pii_found = [
        {
            "type": r.entity_type,
            "score": round(r.score, 2),
        }
        for r in results
    ]

    return {
        "redacted_text": anonymized.text,
        "pii_found": pii_found,
        "has_pii": True,
    }


# ---- Fallback regex-based PII filter (if Presidio not installed) ----
import re

REGEX_PATTERNS = {
    "EMAIL": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b",
    "PHONE": r"\b(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b",
    "SSN": r"\b\d{3}-\d{2}-\d{4}\b",
    "CREDIT_CARD": r"\b\d{4}[-\s]?\d{4}[-\s]?\d{4}[-\s]?\d{4}\b",
}


def redact_pii_regex(text: str) -> dict:
    """Fallback regex-based PII redaction."""
    redacted = text
    found = []
    for pii_type, pattern in REGEX_PATTERNS.items():
        matches = re.findall(pattern, redacted)
        if matches:
            found.extend([{"type": pii_type, "score": 1.0} for _ in matches])
            redacted = re.sub(pattern, f"<{pii_type}>", redacted)

    return {
        "redacted_text": redacted,
        "pii_found": found,
        "has_pii": bool(found),
    }
