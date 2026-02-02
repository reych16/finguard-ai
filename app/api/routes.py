from fastapi import APIRouter
from app.models.schemas import TransactionIn, RiskResult
from app.services.scorer import score_transaction, label_from_score
from app.services.explainer import explain

router = APIRouter()

# Simulamos historial por usuario (para detectar "país nuevo")
USER_COUNTRIES = {
    "u1": {"CR"},
    "u2": {"CR", "US"},
}

@router.post("/risk/score", response_model=RiskResult)
def risk_score(payload: TransactionIn):
    known = USER_COUNTRIES.get(payload.user_id, set())
    is_new_country = payload.country.upper() not in known

    score, reasons = score_transaction(
        amount=payload.amount,
        country=payload.country,
        is_new_country=is_new_country,
        ts=payload.timestamp
    )
    label = label_from_score(score)
    reasons = explain(score, reasons)

    # Actualizamos historial (simulado)
    known.add(payload.country.upper())
    USER_COUNTRIES[payload.user_id] = known

    return RiskResult(
        tx_id=payload.tx_id,
        risk_score=score,
        label=label,
        reasons=reasons
    )
