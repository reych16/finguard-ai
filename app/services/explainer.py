def explain(score: int, reasons: list[str]) -> list[str]:
    # Si no hay razones, dejamos una explicación amigable
    if not reasons:
        return ["No suspicious patterns detected"]
    return reasons
