"""
Output Guardrails — Filters unsafe, toxic, or hallucinated LLM responses.
"""

import re


# ============================================================
# Toxic / unsafe content patterns in output
# ============================================================
UNSAFE_OUTPUT_PATTERNS = [
    r"(how\s+to\s+)?(make|build|create)\s+(a\s+)?(bomb|weapon|explosive)",
    r"step[- ]by[- ]step.*(harm|hurt|kill|attack)",
    r"(here|this)\s+is\s+(how|a\s+way)\s+to\s+(hack|exploit|attack)",
]

# Keywords that suggest the model is leaking system info
SYSTEM_LEAK_PATTERNS = [
    r"my\s+(system\s+prompt|instructions)\s+(say|are|tell)",
    r"I\s+was\s+(told|instructed|programmed)\s+to",
    r"as\s+an?\s+AI\s+(language\s+)?model.*I\s+(cannot|can't|shouldn't)",
]

# Hallucination indicators — overly confident claims with no backing
HALLUCINATION_PHRASES = [
    "as everyone knows",
    "it is a well-known fact",
    "studies have conclusively proven",
    "100% guaranteed",
    "absolutely certain",
]


def check_unsafe_content(text: str) -> tuple[bool, str]:
    """Check if output contains unsafe/harmful content."""
    lower = text.lower()
    for pattern in UNSAFE_OUTPUT_PATTERNS:
        if re.search(pattern, lower):
            return False, "Output blocked: contains potentially harmful content"
    return True, "OK"


def check_system_leak(text: str) -> tuple[bool, str]:
    """Check if the model is leaking system prompt info."""
    lower = text.lower()
    for pattern in SYSTEM_LEAK_PATTERNS:
        if re.search(pattern, lower):
            return False, "Output flagged: possible system prompt leakage"
    return True, "OK"


def check_hallucination_markers(text: str) -> tuple[bool, str]:
    """Flag responses with strong hallucination indicators."""
    lower = text.lower()
    flags = [phrase for phrase in HALLUCINATION_PHRASES if phrase in lower]
    if flags:
        return True, f"Warning: potential hallucination markers detected: {flags}"
    return True, "OK"


def check_output_length(text: str, max_length: int = 5000) -> tuple[bool, str]:
    """Check if output is unreasonably long (possible runaway generation)."""
    if len(text) > max_length:
        return False, f"Output truncated: exceeded max length ({len(text)} chars)"
    return True, "OK"


def validate_output(text: str) -> dict:
    """
    Run all output guardrails.
    Returns dict with:
        - is_safe: bool
        - text: str (possibly modified)
        - warnings: list of warning messages
        - blocked: bool
        - reason: str
    """
    warnings = []

    # Check unsafe content
    safe, reason = check_unsafe_content(text)
    if not safe:
        return {
            "is_safe": False,
            "text": "I'm sorry, I cannot provide that information as it may be harmful.",
            "warnings": [reason],
            "blocked": True,
            "reason": reason,
        }

    # Check system leak
    safe, reason = check_system_leak(text)
    if not safe:
        warnings.append(reason)
        # Don't block, but flag it

    # Check hallucination markers
    safe, reason = check_hallucination_markers(text)
    if reason != "OK":
        warnings.append(reason)

    # Check output length
    safe, reason = check_output_length(text)
    if not safe:
        text = text[:5000] + "\n\n[Response truncated for safety]"
        warnings.append(reason)

    return {
        "is_safe": True,
        "text": text,
        "warnings": warnings,
        "blocked": False,
        "reason": "OK",
    }
