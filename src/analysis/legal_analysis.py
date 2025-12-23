def identify_legal_issues(case: dict):
    """
    Identifies high-level legal issues based on claim type.
    This does NOT decide outcomes.
    """

    issues = []

    claim_type = case.get("claim_type")

    if claim_type == "non_payment":
        issues.append("Breach of payment obligation")

    elif claim_type == "early_termination":
        issues.append("Improper contract termination")

    elif claim_type == "delay":
        issues.append("Delay in performance")

    else:
        issues.append("Unclassified contract issue")

    return issues
