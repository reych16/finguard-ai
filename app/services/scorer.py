from __future__ import annotations

from datetime import datetime
from typing import List, Tuple

# --- Config (ajustable) ---
HIGH_AMOUNT = 150000          # CRC
VERY_HIGH_AMOUNT = 300000     # CRC
NIGHT_HOURS = {0, 1, 2, 3, 4}

HIGH_RISK_COUNTRIES = {"unknown", "xx"}  # demo


def score_transaction(
    amount: float,
    country: str,
    is_new_country: bool,
    ts: datetime
) -> Tuple[int, List[str]]:
    """
    Returns:
      score: int (0..100)
      reasons: list[str] (machine-friendly reasons)
    """
    score = 0
    reasons: List[str] = []

    # Normalize inputs
    c = (country or "").strip().lower()

    # 1) Amount (gradual)
    if amount >= VERY_HIGH_AMOUNT:
        score += 55
        reasons.append("very_high_amount")
    elif amount >= HIGH_AMOUNT:
        score += 35
        reasons.append("high_amount")
    elif amount >= 50000:
        score += 15
        reasons.append("medium_amount")

    # 2) New country for the user
    if is_new_country:
        score += 30
        reasons.append("new_country_for_user")

    # 3) Night activity
    if ts.hour in NIGHT_HOURS:
        score += 15
        reasons.append("unusual_hour_night")

    # 4) Suspicious country code
    if c in HIGH_RISK_COUNTRIES:
        score += 20
        reasons.append("suspicious_country_code")

    # clamp 0..100
    score = max(0, min(score, 100))

    # If nothing triggered, add a reason to avoid empty array (optional)
    if not reasons:
        reasons.append("normal_activity")

    return score, reasons


def label_from_score(score: int) -> str:
    if score >= 70:
        return "HIGH_RISK"
    if score >= 40:
        return "REVIEW"
    return "NORMAL"
