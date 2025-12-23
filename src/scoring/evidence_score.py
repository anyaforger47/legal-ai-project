def compute_evidence_score(case: dict) -> float:
    """
    Computes a score based on the amount of supporting evidence.
    Evidence is expected as a list.
    """

    score = 0.0

    evidence = case.get("evidence_list", [])

    if not isinstance(evidence, list):
        return score

    if len(evidence) >= 1:
        score += 0.2

    if len(evidence) >= 3:
        score += 0.3

    return score
