def document_score(case: dict) -> float:
    """
    Computes a score based on presence of key legal documents.
    For contract cases, the contract itself is mandatory.
    """

    score = 0.0

    if case.get("contract_present") is True:
        score += 0.4

    return score
