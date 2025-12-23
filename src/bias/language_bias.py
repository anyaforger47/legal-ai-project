from transformers import pipeline

# Load sentiment analysis model once
_sentiment_pipeline = pipeline("sentiment-analysis")

def language_bias_score(text: str) -> float:
    """
    Returns a bias score based on emotional language.
    Higher score = higher bias risk.
    """

    if not text or not isinstance(text, str):
        return 0.0

    result = _sentiment_pipeline(text)[0]

    if result["label"] == "NEGATIVE":
        return result["score"]  # value between 0 and 1

    return 0.1
