from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List

class TransactionIn(BaseModel):
    tx_id: str
    user_id: str
    amount: float
    currency: str = "CRC"
    merchant: str
    country: str
    channel: str  # web, mobile, pos
    timestamp: datetime

class RiskResult(BaseModel):
    tx_id: str
    risk_score: int
    label: str  # NORMAL / REVIEW / HIGH_RISK
    reasons: List[str]
