from triage import estimate_severity, short_summary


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
