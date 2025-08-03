import pytest
from fastapi.testclient import TestClient
from app import app  # your FastAPI instance

client = TestClient(app)

# ✅ Sample sentence inputs and expected rough labels
test_cases = [
    ("I absolutely loved this movie!", "Positive"),
    ("This was the worst service I’ve ever experienced.", "Negative"),
    ("Not bad at all.", "Positive"),                                   # negation flip
    ("I do not dislike cabin cruisers.", "Positive"),                 # double negation
    ("It’s not terrible—or maybe it’s just okay.", "Positive"),       # trailing sentiment
    ("Worst. Idea. Ever.", "Negative"),
    ("", "Negative"),                                                  # empty might default to Negative
    ("😊👍", "Positive"),                                              # emojis-only
    ("The plot was long but the acting saved it.", "Positive"),       # mixed clauses
]

@pytest.mark.parametrize("text,expected", test_cases)
def test_predict_endpoint_text(text, expected):
    payload = {"text": text}
    response = client.post("/predict", json=payload)
    assert response.status_code == 200, response.text
    resp = response.json()
    assert resp["label"] in ["Positive", "Negative"]
    assert isinstance(resp["confidence"], float)
    assert 0.0 <= resp["confidence"] <= 1.0
    # For clear sentiment cases, check the predicted label:
    if "worst" in text or text.strip() in ["", "Worst. Idea. Ever."]:
        assert resp["label"] == "Negative"
    elif "loved" in text or "😊" in text:
        assert resp["label"] == "Positive"

# ❌ 422 error if "text" field missing
def test_missing_field_error():
    response = client.post("/predict", json={"txt": "should fail"})
    assert response.status_code == 422

# ❌ 422 error if non-JSON content
def test_non_json_payload():
    response = client.post("/predict", data="text=hello")
    assert response.status_code == 422

