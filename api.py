from fastapi import FastAPI
from pydantic import BaseModel
import threading

app = FastAPI()

classifier = None


def load_model():
    global classifier
    if classifier is None:
        from transformers import pipeline
        classifier = pipeline(
            "sentiment-analysis",
            model="distilbert-base-uncased-finetuned-sst-2-english"
        )


# 🔥 preload model in background after startup
@app.on_event("startup")
def startup_event():
    thread = threading.Thread(target=load_model)
    thread.start()


class CaseInput(BaseModel):
    narrative_text: str


@app.post("/analyze-case")
def analyze_case(data: CaseInput):
    if classifier is None:
        return {
            "status": "WARMING_UP",
            "message": "Model is loading, please retry in 20 seconds"
        }

    result = classifier(data.narrative_text)
    return {"result": result}
