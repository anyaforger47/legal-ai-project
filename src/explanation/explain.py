def generate_explanation(refused: bool, reasons: list, confidence: float):
    """
    Generates a human-readable explanation of system behavior.
    """

    if refused:
        explanation = "Automated analysis was refused due to the following reasons:\n"
        for reason in reasons:
            explanation += f"- {reason}\n"
        explanation += "\nUser is advised to seek human legal review."
        return explanation

    explanation = (
        "Case passed safety checks and was analyzed at a high level.\n"
        f"Overall confidence score: {confidence:.2f}\n"
        "This is not a legal opinion or judgment."
    )

    return explanation
