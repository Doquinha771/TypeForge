from typeforge.app import create_app


def test_home_loads():
    app = create_app()
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert b"TypeForge" in response.data


def test_api_rejects_empty_text():
    app = create_app()
    client = app.test_client()

    response = client.post("/api/type", json={"text": "", "speed": "normal"})

    assert response.status_code == 400
    assert response.get_json()["error"] == "Texto vazio."


def test_api_rejects_invalid_speed():
    app = create_app()
    client = app.test_client()

    response = client.post("/api/type", json={"text": "ola", "speed": "turbo"})

    assert response.status_code == 400
    assert response.get_json()["error"] == "Velocidade invalida."
