from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


VALID_PAYLOAD = {
    "odor": "f",
    "bruises": "f",
    "gill_color": "b",
    "spore_print_color": "w",
    "cap_color": "n",
    "habitat": "p",
}


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_home_page_renders():
    response = client.get("/")

    assert response.status_code == 200
    assert "Mushroom Safety Predictor" in response.text


def test_predict_returns_prediction_and_confidence():
    response = client.post("/predict", json=VALID_PAYLOAD)

    assert response.status_code == 200
    data = response.json()
    assert data["prediction"] in {"Poisonous", "Edible"}
    assert 0 <= data["confidence"] <= 100


def test_predict_rejects_invalid_feature_code():
    response = client.post("/predict", json={**VALID_PAYLOAD, "odor": "invalid"})

    assert response.status_code == 422
