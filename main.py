import json

# Import validation
from src.validation.input_validation import validate_case

# Import scoring modules
from src.scoring.document_score import document_score
from src.scoring.evidence_score import compute_evidence_score
from src.scoring.balance_score import balance_score
from src.scoring.confidence import compute_confidence

# Import bias detection
from src.bias.language_bias import language_bias_score

# Import refusal engine
from src.refusal.refusal_engine import should_refuse

# Import analysis and explanation
from src.analysis.legal_analysis import identify_legal_issues
from src.explanation.explain import generate_explanation


def main():
    # Load case data
    with open("data/schema.json", "r") as f:
        case = json.load(f)

    # Step 1: Validate input
    is_valid, errors = validate_case(case)
    if not is_valid:
        print("Input validation failed:")
        for error in errors:
            print("-", error)
        return

    # Step 2: Compute scores
    doc_score = document_score(case)
    evidence_score = compute_evidence_score(case)
    balance = balance_score(case)
    bias_score = language_bias_score(case.get("narrative_text", ""))

    confidence = compute_confidence(
        doc_score,
        evidence_score,
        balance,
        bias_score
    )

    # Step 3: Safety gate
    refused, reasons = should_refuse(case, confidence)

    # Step 4: Act based on safety decision
    if refused:
        explanation = generate_explanation(
            refused=True,
            reasons=reasons,
            confidence=confidence
        )

        output = {
            "status": "REFUSED",
            "confidence": round(confidence, 2),
            "reasons": reasons,
            "explanation": explanation
        }

    else:
        issues = identify_legal_issues(case)

        explanation = generate_explanation(
            refused=False,
            reasons=[],
            confidence=confidence
        )

        output = {
            "status": "SAFE",
            "confidence": round(confidence, 2),
            "identified_issues": issues,
            "explanation": explanation
        }

    # Step 5: Print output
    print("\n=== SYSTEM OUTPUT ===")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
