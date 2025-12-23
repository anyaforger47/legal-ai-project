def validate_case(case: dict):
    """
    Validates whether the case input follows the required schema.
    Returns (is_valid: bool, errors: list)
    """

    errors = []

    required_fields = [
        "case_id",
        "case_type",
        "submitter_role",
        "jurisdiction",
        "contract_present",
        "claim_type",
        "evidence_list",
        "counterparty_response",
        "narrative_text"
    ]

    for field in required_fields:
        if field not in case:
            errors.append(f"Missing field: {field}")

    if case.get("case_type") != "contract":
        errors.append("Unsupported case type")

    if case.get("submitter_role") not in ["plaintiff", "defendant"]:
        errors.append("Invalid submitter role")

    if not isinstance(case.get("evidence_list", []), list):
        errors.append("Evidence list must be a list")

    if not isinstance(case.get("contract_present"), bool):
        errors.append("contract_present must be boolean")

    is_valid = len(errors) == 0
    return is_valid, errors
