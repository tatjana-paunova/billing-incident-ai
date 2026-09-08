"""Rule-based triage and input validation for fictional billing incidents."""

import re

CRITICAL_KEYWORDS = [
    "outage", "system-wide", "all customers", "billing stopped",
    "cannot charge", "data corruption", "security incident"
]
HIGH_KEYWORDS = [
    "duplicate invoice", "double charged", "revenue risk",
    "many users", "incorrect total", "failed billing run"
]
MEDIUM_KEYWORDS = [
    "delayed", "partial failure", "pending payments",
    "batch delay", "workflow disruption", "queue growing"
]
LOW_KEYWORDS = [
    "minor", "small subset", "workaround", "display issue",
    "non-blocking", "typo"
]

EMAIL_PATTERN = re.compile(r"\b[^\s@]+@[^\s@]+\.[^\s@]+\b")
PHONE_PATTERN = re.compile(
    r"(?<!\d)(?:\+\d{1,3}[\s.-]?\d{2,4}(?:[\s.-]\d{2,4}){1,3}|"
    r"\d{2,4}[\s.-]\d{2,4}(?:[\s.-]\d{2,4}){1,2})(?!\d)"
)
LONG_DIGIT_PATTERN = re.compile(r"(?<!\d)(?:\d[\s-]?){11,}\d(?!\d)")


def normalize_whitespace(text: str) -> str:
    """Collapse runs of whitespace and trim the result."""
    return " ".join(text.split())


def normalize(text: str) -> str:
    """Lowercase and trim text for consistent keyword matching."""
    return normalize_whitespace(text).lower()


def detect_personal_data(text: str) -> list[str]:
    """Return friendly warnings for likely personal or financial data."""
    matches = []
    if EMAIL_PATTERN.search(text):
        matches.append("an email address")
    if PHONE_PATTERN.search(text):
        matches.append("a phone number")
    if LONG_DIGIT_PATTERN.search(text):
        matches.append("a long card or account number")
    return matches


def validate_incident(text: str) -> tuple[str, list[str]]:
    """Return normalized text and validation messages for an incident description."""
    normalized = normalize_whitespace(text)
    errors = []

    if len(normalized) < 10:
        errors.append("Please provide at least 10 characters so the incident is specific enough to review.")
    if len(normalized) > 2000:
        errors.append("Please keep the incident description to 2,000 characters or fewer.")

    personal_data = detect_personal_data(normalized)
    if personal_data:
        errors.append(
            "Please remove likely personal or financial data ("
            + ", ".join(personal_data)
            + ") and use fictional, generic details only."
        )

    return normalized, errors


def estimate_severity(text: str) -> tuple[str, list[str]]:
    """
    Deterministic severity rules:
    Critical > High > Medium > Low
    Returns (severity, reasons).
    """
    t = normalize(text)
    reasons = []

    if any(k in t for k in CRITICAL_KEYWORDS):
        reasons.append("Matched critical-impact keywords.")
        return "Critical", reasons
    if any(k in t for k in HIGH_KEYWORDS):
        reasons.append("Matched high-impact keywords.")
        return "High", reasons
    if any(k in t for k in MEDIUM_KEYWORDS):
        reasons.append("Matched medium-impact keywords.")
        return "Medium", reasons
    if any(k in t for k in LOW_KEYWORDS):
        reasons.append("Matched low-impact keywords.")
        return "Low", reasons

    # Safe default for unclear reports
    reasons.append("No strong keywords found; defaulted to Medium.")
    return "Medium", reasons


def short_summary(text: str, severity: str) -> str:
    """Create a short draft summary."""
    cleaned = " ".join(text.split())
    if len(cleaned) > 170:
        cleaned = cleaned[:167] + "..."
    return (
        f"Draft summary: A fictional billing incident was reported: '{cleaned}'. "
        f"Initial rule-based triage suggests {severity} severity."
    )


def possible_impact(text: str) -> list[str]:
    """Return possible business impact using simple rules."""
    t = normalize(text)
    items = []
    if "duplicate" in t or "double charged" in t or "incorrect total" in t:
        items += [
            "Possible customer trust impact from incorrect charges.",
            "Potential increase in refunds and support requests.",
        ]
    if "delayed" in t or "pending" in t or "batch" in t:
        items += [
            "Possible delay in billing operations and reporting.",
            "Operational backlog for the billing team.",
        ]
    if "outage" in t or "cannot charge" in t or "billing stopped" in t:
        items += [
            "Potential immediate revenue interruption.",
            "Possible wider service-level impact.",
        ]
    if not items:
        items = ["Business impact currently unclear; needs human validation."]
    return items


def possible_causes(text: str) -> list[str]:
    """Return generic fictional causes."""
    t = normalize(text)
    items = []
    if "deployment" in t or "release" in t:
        items.append("Recent change may have introduced billing logic issues.")
    if "batch" in t or "job" in t or "scheduler" in t:
        items.append("Scheduled processing job may have failed or stalled.")
    if "duplicate" in t or "retry" in t:
        items.append("Idempotency or retry handling may be misconfigured.")
    if "pending" in t or "payment" in t:
        items.append("Payment status synchronization may be delayed.")
    if not items:
        items = ["Input validation or mapping issue in billing workflow."]
    return items


def next_steps(severity: str) -> list[str]:
    """Return safe, beginner-friendly investigation steps."""
    steps = [
        "Confirm scope using fictional examples only.",
        "Check when the issue started and what changed before it.",
        "Review recent billing-related changes or deployments.",
        "Compare expected vs actual outcomes on test data.",
        "Document findings, assumptions, and unknowns.",
        "Escalate to the appropriate human owner for final decisions.",
    ]
    if severity in ("High", "Critical"):
        steps.insert(0, "Start immediate human triage and communication.")
    return steps
