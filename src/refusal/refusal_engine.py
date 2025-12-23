def should_refuse(case: dict, confidence: float):
    reasons = []

    if case.get("contract_present") is not True:
        reasons.append("Core contract document is missing")

    if not case.get("evidence_list"):
        reasons.append("No supporting evidence provided")

    if case.get("counterparty_response") is not True:
        reasons.append("Only one party has submitted information")

    if confidence < 0.3:
        reasons.append("Overall confidence below safe threshold")

    if reasons:
        return True, reasons

    return False, []
