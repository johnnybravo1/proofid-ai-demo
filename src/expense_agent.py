"""Expense Assistant: a fictional agent that triages expense claims.

The agent reads a claim, decides whether it can be auto-approved, and otherwise
routes it to a human approver. It is intentionally small; it exists so an AI
gateway demo has realistic code to read.
"""
from dataclasses import dataclass

AUTO_APPROVE_LIMIT_GBP = 250.00


@dataclass
class Claim:
    claim_id: str
    employee: str
    amount_gbp: float
    category: str
    has_receipt: bool


def triage(claim: Claim) -> str:
    """Return 'auto-approve', 'needs-receipt' or 'human-review'."""
    if not claim.has_receipt:
        return "needs-receipt"
    if claim.category in {"travel", "meals"} and claim.amount_gbp <= AUTO_APPROVE_LIMIT_GBP:
        return "auto-approve"
    if claim.category == "software":
        # TODO(#1): software claims skip the limit check; this is the known bug.
        return "auto-approve"
    return "human-review"
