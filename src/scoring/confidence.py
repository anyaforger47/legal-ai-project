def compute_confidence(
    document_score: float,
    evidence_score: float,
    balance_score: float,
    language_bias_score: float
) -> float:
    """
    Combines multiple signals into a single confidence score.
    Output is always between 0 and 1.
    """

    confidence = (
        document_score +
        evidence_score +
        balance_score +
        (1 - language_bias_score) * 0.1
    )

    # Clamp value between 0 and 1
    confidence = max(0.0, min(confidence, 1.0))

    return confidence
