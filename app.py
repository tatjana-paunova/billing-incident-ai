import streamlit as st

# ------------------------------------------------------------
# Billing Incident Assistant (Version 1 - Rule Based)
# Safe prototype for FICTIONAL incidents only.
# No external APIs, no storage, no uploads.
# ------------------------------------------------------------

st.set_page_config(page_title="Billing Incident Assistant", page_icon="🧾")
st.title("🧾 Billing Incident Assistant (V1)")
st.caption("Simple rule-based incident triage for learning and practice.")

# Safety warnings required for this project
st.warning(
    "Use fictional, generic incident descriptions only. "
    "Do not enter real customer, personal, or confidential data."
)
st.error("Human review required before action.")


def normalize(text: str) -> str:
    """Lowercase and trim text for consistent keyword matching."""
    return text.lower().strip()


def estimate_severity(text: str) -> tuple[str, list[str]]:
    """
    Deterministic severity rules:
    Critical > High > Medium > Low
    Returns (severity, reasons).
    """
    t = normalize(text)
    reasons = []

    critical = [
        "outage", "system-wide", "all customers", "billing stopped",
        "cannot charge", "data corruption", "security incident"
    ]
    high = [
        "duplicate invoice", "double charged", "revenue risk",
        "many users", "incorrect total", "failed billing run"
    ]
    medium = [
        "delayed", "partial failure", "pending payments",
        "batch delay", "workflow disruption", "queue growing"
    ]
    low = [
        "minor", "small subset", "workaround", "display issue",
        "non-blocking", "typo"
    ]

    if any(k in t for k in critical):
        reasons.append("Matched critical-impact keywords.")
        return "Critical", reasons
    if any(k in t for k in high):
        reasons.append("Matched high-impact keywords.")
        return "High", reasons
    if any(k in t for k in medium):
        reasons.append("Matched medium-impact keywords.")
        return "Medium", reasons
    if any(k in t for k in low):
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


incident = st.text_area(
    "Enter fictional billing incident description:",
    placeholder="Example: Several invoices were generated twice after a release, and some payments remain pending.",
    height=160,
)

if st.button("Analyze incident"):
    if not incident.strip():
        st.info("Please enter a fictional incident description.")
    else:
        severity, reasons = estimate_severity(incident)
        summary = short_summary(incident, severity)

        st.subheader("Draft Analysis")
        st.write(f"**Suggested Severity:** {severity}")

        with st.expander("Why this severity?"):
            for r in reasons:
                st.write(f"- {r}")

        st.write("**Short Incident Summary**")
        st.write(summary)

        st.write("**Possible Business Impact**")
        for i in possible_impact(incident):
            st.write(f"- {i}")

        st.write("**Possible Causes**")
        for c in possible_causes(incident):
            st.write(f"- {c}")

        st.write("**Recommended Safe Investigation Steps**")
        for s in next_steps(severity):
            st.write(f"- {s}")

        st.error("Human review required before action.")
