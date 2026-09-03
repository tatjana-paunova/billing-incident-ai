# SAFETY.md

## Safety Policy (Version 1 - Beginner)

This project is a **learning and prototype tool** for billing incident analysis.

It must be safe by default.

---

## Scope of Version 1

Version 1 is intentionally simple:

- Python + Streamlit only
- rule-based analysis (no external AI API)
- fictional incidents only
- educational use and internal practice only

---

## Allowed Input Data

Only use **fictional, generic incident descriptions**.

Allowed examples:

- “Several invoices were generated twice after a deployment.”
- “Some payments show as pending for longer than expected.”
- “A batch job failed and daily billing summary was delayed.”

---

## Strictly Prohibited Data

Do **not** include:

- real customer data
- personal data (names, emails, phone numbers, addresses)
- account numbers, card data, bank details
- credentials, tokens, keys, secrets
- internal company server names, hostnames, IPs, URLs
- real production logs
- any confidential or proprietary business information

If uncertain, treat the data as unsafe and do not use it.

---

## Human Review Required

All outputs from this tool are **suggestions only**.

They are not facts, not final diagnosis, and not production decisions.

A qualified human reviewer must always validate:

- incident summary
- severity level
- possible impact
- possible causes
- recommended next steps

---

## Output Safety Rules

The app should:

1. clearly label output as **draft analysis**
2. avoid certainty language when evidence is limited
3. avoid naming real systems, companies, or customers
4. keep recommendations generic and reversible where possible
5. include a visible warning: **“Human review required before action.”**

---

## Severity Guidance (Rule-Based)

Severity in Version 1 is a rough estimate for triage only.

Example rule-of-thumb:

- **High**: revenue risk, many users affected, data inconsistency
- **Medium**: partial workflow disruption, delayed processing
- **Low**: minor issue, workaround exists, limited impact

Final severity is decided by humans.

---

## Development Guardrails

When adding code or examples:

- keep examples fictional
- prefer simple deterministic rules first
- avoid hidden complexity
- document assumptions
- test with safe dummy data only

---

## Incident Handling Disclaimer

This repository does **not** replace incident management processes, on-call procedures, legal/compliance review, or security response.

Use it to support structured thinking, not to automate critical decisions.

---

## Required UI Warning Text (for Streamlit)

The interface should display this warning clearly:
**“This is a prototype assistant using fictional data and rule-based analysis. Output is advisory only. Human review is required before any operational action.”**
