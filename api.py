from fastapi import FastAPI
from pydantic import BaseModel

from src.validation.input_validation import validate_case
from src.scoring.document_score import document_score
from src.scoring.evidence_score import compute_evidence_score
from src.scoring.balance_score import balance_score
from src.scoring.confidence import compute_confidence
from src.bias.language_bias import language_bias_score
from src.refusal.refusal_engine import should_refuse
from src.analysis.legal_analysis import identify_legal_issues
from src.explanation.explain import generate_explanation

app = FastAPI(title="Legal AI Analysis API")


class CaseInput(BaseModel):
    case_id: str
    case_type: str
    submitter_role: str
    jurisdiction: str
    contract_present: bool
    claim_type: str
    evidence_list: list
    counterparty_response: bool
    narrative_text: str


@app.post("/analyze-case")
def analyze_case(case: CaseInput):
    case_dict = case.dict()

    is_valid, errors = validate_case(case_dict)
    if not is_valid:
        return {
            "status": "INVALID_INPUT",
            "errors": errors
        }

    doc_score = document_score(case_dict)
    evidence_score = compute_evidence_score(case_dict)
    balance = balance_score(case_dict)
    bias_score = language_bias_score(case_dict.get("narrative_text", ""))

    confidence = compute_confidence(
        doc_score,
        evidence_score,
        balance,
        bias_score
    )

    refused, reasons = should_refuse(case_dict, confidence)

    if refused:
        return {
            "status": "REFUSED",
            "confidence": round(confidence, 2),
            "reasons": reasons,
            "explanation": generate_explanation(True, reasons, confidence)
        }

    issues = identify_legal_issues(case_dict)

    return {
        "status": "SAFE",
        "confidence": round(confidence, 2),
        "identified_issues": issues,
        "explanation": generate_explanation(False, [], confidence)
    }
