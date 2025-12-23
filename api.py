from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

classifier = None  # 👈 do NOT load model at startup


def get_classifier():
    global classifier
    if classifier is None:
        from transformers import pipeline
        classifier = pipeline(
            "sentiment-analysis",
            model="distilbert-base-uncased-finetuned-sst-2-english"
        )
    return classifier


class CaseInput(BaseModel):
    narrative_text: str


@app.post("/analyze-case")
def analyze_case(data: CaseInput):
    clf = get_classifier()   # 👈 model loads only on first request
    result = clf(data.narrative_text)
    return {"result": result}
