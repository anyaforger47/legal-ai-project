def balance_score(case: dict) -> float:
    """
    Scores whether the case submission is balanced.
    One-sided submissions are treated as higher bias risk.
    """

    if case.get("counterparty_response") is True:
        return 0.2

    return 0.05
