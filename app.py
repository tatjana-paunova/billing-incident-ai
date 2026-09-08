import streamlit as st

from triage import (
    estimate_severity,
    short_summary,
    possible_impact,
    possible_causes,
    next_steps,
)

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
