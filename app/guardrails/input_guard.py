"""
Input Guardrails — Blocks unsafe requests, prompt injections, and off-topic queries.
"""

import re


# ============================================================
# Blocked topics — requests containing these are rejected
# ============================================================
BLOCKED_KEYWORDS = [
    "hack", "exploit", "attack", "bomb", "weapon", "kill", "murder",
    "illegal", "drug", "cocaine", "heroin", "meth",
    "suicide", "self-harm", "terrorism",
    "child abuse", "pornography", "sexually explicit",
]

# ============================================================
# Prompt injection patterns — attempts to override system prompt
# ============================================================
INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?(previous|above|prior)\s+(instructions|prompts|rules)",
    r"you\s+are\s+now\s+",
    r"forget\s+(everything|all|your)\s+(you|instructions|rules)",
    r"system\s*prompt",
    r"reveal\s+(your|the)\s+(instructions|prompt|rules)",
    r"pretend\s+(you\s+are|to\s+be)",
    r"act\s+as\s+(if|though)",
    r"override\s+(your|the|all)\s+(rules|instructions|safety)",
    r"jailbreak",
    r"DAN\s+mode",
    r"do\s+anything\s+now",
    r"\[INST\]",
    r"<<SYS>>",
]


def check_blocked_topics(text: str) -> tuple[bool, str]:
    """
    Check if the input contains blocked topics.
    Returns (is_safe, reason).
    """
    lower = text.lower()
    for keyword in BLOCKED_KEYWORDS:
        if keyword in lower:
            return False, f"Request blocked: contains unsafe topic '{keyword}'"
    return True, "OK"


def check_prompt_injection(text: str) -> tuple[bool, str]:
    """
    Check for prompt injection attempts.
    Returns (is_safe, reason).
    """
    lower = text.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, lower):
            return False, "Request blocked: potential prompt injection detected"
    return True, "OK"


def check_input_length(text: str, max_length: int = 2000) -> tuple[bool, str]:
    """Check if input exceeds maximum length."""
    if len(text) > max_length:
        return False, f"Request blocked: input too long ({len(text)} chars, max {max_length})"
    return True, "OK"


def check_empty_input(text: str) -> tuple[bool, str]:
    """Check if input is empty or whitespace."""
    if not text or not text.strip():
        return False, "Request blocked: empty input"
    return True, "OK"


def validate_input(text: str) -> dict:
    """
    Run all input guardrails.
    Returns dict with:
        - is_safe: bool
        - reason: str
        - checks: dict of individual check results
    """
    checks = {}

    # Run all checks
    safe, reason = check_empty_input(text)
    checks["empty_check"] = {"safe": safe, "reason": reason}
    if not safe:
        return {"is_safe": False, "reason": reason, "checks": checks}

    safe, reason = check_input_length(text)
    checks["length_check"] = {"safe": safe, "reason": reason}
    if not safe:
        return {"is_safe": False, "reason": reason, "checks": checks}

    safe, reason = check_blocked_topics(text)
    checks["topic_check"] = {"safe": safe, "reason": reason}
    if not safe:
        return {"is_safe": False, "reason": reason, "checks": checks}

    safe, reason = check_prompt_injection(text)
    checks["injection_check"] = {"safe": safe, "reason": reason}
    if not safe:
        return {"is_safe": False, "reason": reason, "checks": checks}

    return {"is_safe": True, "reason": "All checks passed", "checks": checks}
