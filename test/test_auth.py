import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.auth_services import user_df
from app.core.tokens import verify_access_token

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_users():
    user_df.clear()
    yield
    user_df.clear()


@pytest.fixture
def registered_user():
    payload = {
        "username": "testman",
        "email": "testman738@example.com",
        "password": "Test@123",
    }
    response = client.post("/auth/register", json=payload)
    assert response.status_code == 201
    return payload

# test for successful registration
def test_register_user():
    response = client.post("/auth/register", json={
        "username": "testman",
        "email": "testman738@example.com",
        "password": "Test@123",
    })
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "testman"
    assert data["email"] == "testman738@example.com"
    assert "id" in data
    assert "password" not in data
    assert "hashed_password" not in data

# test for duplicate email
def test_duplicate_email(registered_user):
    response = client.post("/auth/register", json={
        "username": "anotheruser",
        "email": registered_user["email"],
        "password": "Test@123",
    })
    assert response.status_code == 409
    assert response.json()["detail"] == "email already existed"

# 
def test_duplicate_username(registered_user):
    response = client.post("/auth/register", json={
        "username": registered_user["username"],
        "email": "other@example.com",
        "password": "Test@123",
    })
    assert response.status_code == 409
    assert response.json()["detail"] == "username already existed"

# test for invalid email
def test_invalid_email():
    response = client.post("/auth/register", json={
        "username": "testman",
        "email": "testman738example.com",
        "password": "Test@123",
    })
    assert response.status_code == 422
    assert any(err["loc"] == ["body", "email"] for err in response.json()["detail"])

# test for if short password
def test_short_password():
    response = client.post("/auth/register", json={
        "username": "testman",
        "email": "testman738@example.com",
        "password": "Tet@12",
    })
    assert response.status_code == 422
    assert any(err["loc"] == ["body", "password"] for err in response.json()["detail"])

# test for login success
def test_login_success(registered_user):
    response = client.post("/auth/login", json={
        "email": registered_user["email"],
        "password": registered_user["password"],
    })
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == registered_user["username"]
    assert data["email"] == registered_user["email"]
    assert "id" in data
    assert "password" not in data
    assert "hashed_password" not in data
    assert "access_token" in data
    assert data["token_type"] == "bearer"

    token = data["access_token"]

    user_id = verify_access_token(token)

    assert str(user_id) == data["id"]

# test for wrong password
def test_wrong_password(registered_user):
    response = client.post("/auth/login", json={
        "email": registered_user["email"],
        "password": "Wrong@123",
    })
    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid credentials"

# test for user not found
def test_user_not_found():
    response = client.post("/auth/login", json={
        "email": "missing@example.com",
        "password": "Test@123",
    })
    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid credentials"
    
# profile route test 
def test_get_profile(registered_user):

    login = client.post("/auth/login", json={
        "email": registered_user["email"],
        "password": registered_user["password"]
    })

    assert login.status_code == 200

    token = login.json()["access_token"]

    response = client.get(
        "/auth/me",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["email"] == registered_user["email"]
    assert data["id"] == login.json()["id"]
    assert "hashed_password" not in data
    