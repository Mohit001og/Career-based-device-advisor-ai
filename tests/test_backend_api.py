from fastapi.testclient import TestClient

from backend.main import app


client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_devices_endpoint_returns_dataset():
    response = client.get("/devices")

    assert response.status_code == 200
    body = response.json()
    assert body["count"] > 0
    assert "future_proof_score" in body["devices"][0]


def test_recommendations_endpoint_returns_ranked_devices():
    response = client.post(
        "/recommendations",
        json={
            "budget": 150000,
            "min_ram": 16,
            "preferred_cpu": "i7",
            "gpu_required": True,
        },
    )

    assert response.status_code == 200
    body = response.json()
    assert body["count"] <= 3
    assert body["devices"]
    assert all(device["price"] <= 150000 for device in body["devices"])


def test_profile_endpoint_builds_analysis_and_recommendations():
    response = client.post(
        "/profile",
        json={
            "career_role": "AI Engineer",
            "budget": 190000,
            "usage_duration": "4 Years",
            "selected_tasks": ["AI/ML", "Coding"],
        },
    )

    assert response.status_code == 200
    body = response.json()
    assert body["analysis"]["recommended_specs"]["Memory (RAM)"] == "16 GB or higher"
    assert body["recommendations"]


def test_compare_endpoint_rejects_same_device():
    response = client.post(
        "/compare",
        json={"device_a": "MacBook Air 13 M2", "device_b": "MacBook Air 13 M2"},
    )

    assert response.status_code == 400
