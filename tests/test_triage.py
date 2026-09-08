from triage import (
    detect_personal_data,
    estimate_severity,
    normalize_whitespace,
    short_summary,
    validate_incident,
)


def test_normalize_whitespace_collapses_and_trims_text():
    assert normalize_whitespace("  Billing\n\t outage   reported.  ") == "Billing outage reported."


def test_validate_incident_accepts_normalized_generic_description():
    normalized, errors = validate_incident("  Billing\n\t outage   reported.  ")
    assert normalized == "Billing outage reported."
    assert errors == []


def test_validate_incident_rejects_too_short_description():
    _, errors = validate_incident("Too short")
    assert any("at least 10 characters" in error for error in errors)


def test_validate_incident_rejects_too_long_description():
    _, errors = validate_incident("a" * 2001)
    assert any("2,000 characters or fewer" in error for error in errors)


def test_detect_personal_data_finds_email_phone_and_long_digits():
    text = "Contact test@example.com or +46 70 123 45 67; account 1234-5678-9012."
    matches = detect_personal_data(text)
    assert matches == ["an email address", "a phone number", "a long card or account number"]


def test_validate_incident_rejects_personal_data():
    _, errors = validate_incident("Payment failed for test@example.com")
    assert any("personal or financial data" in error for error in errors)


def test_critical_severity():
    severity, reasons = estimate_severity("System-wide outage: billing stopped for all customers.")
    assert severity == "Critical"
    assert reasons == ["Matched critical-impact keywords."]


def test_high_severity():
    severity, reasons = estimate_severity("Customers were double charged on their invoices.")
    assert severity == "High"
    assert reasons == ["Matched high-impact keywords."]


def test_medium_severity():
    severity, reasons = estimate_severity("Batch delay caused pending payments to build up.")
    assert severity == "Medium"
    assert reasons == ["Matched medium-impact keywords."]


def test_low_severity():
    severity, reasons = estimate_severity("Minor display issue affecting a small subset of users.")
    assert severity == "Low"
    assert reasons == ["Matched low-impact keywords."]


def test_default_medium_when_no_keywords_match():
    severity, reasons = estimate_severity("Something odd happened with an invoice.")
    assert severity == "Medium"
    assert reasons == ["No strong keywords found; defaulted to Medium."]


def test_whitespace_only_input_defaults_to_medium():
    severity, reasons = estimate_severity("   \n\t  ")
    assert severity == "Medium"
    assert reasons == ["No strong keywords found; defaulted to Medium."]


def test_short_summary_truncates_long_text():
    long_text = "a" * 200
    summary = short_summary(long_text, "Medium")
    # cleaned text truncated to 167 chars + "..."
    assert ("a" * 167 + "...") in summary
    assert "Medium severity" in summary


def test_short_summary_keeps_short_text_untouched():
    text = "Short incident description."
    summary = short_summary(text, "Low")
    assert text in summary
    assert "Low severity" in summary
