from src.expense_agent import Claim, triage


def test_small_travel_claim_is_auto_approved():
    assert triage(Claim("C-100", "alex", 42.50, "travel", True)) == "auto-approve"


def test_missing_receipt_is_returned():
    assert triage(Claim("C-101", "sam", 12.00, "meals", False)) == "needs-receipt"


def test_large_claim_needs_human_review():
    assert triage(Claim("C-102", "jo", 900.00, "travel", True)) == "human-review"


def test_large_software_claim_needs_human_review():
    # Regression test for #1
    assert triage(Claim("C-200", "alex", 4800.00, "software", True)) == "human-review"
