from fastapi.testclient import TestClient
from main import app



client = TestClient(app)

def test_create_user():
    response = client.post(
        "/users",
        json={
            "name": "José Teste",
            "email": "teste@email.com",
            "password": "123456"
        }
    )

    assert response.status_code == 200
    data = response.json()

    assert data["name"] == "José Teste"
    assert data["email"] == "teste@email.com"
    assert "password" not in data
