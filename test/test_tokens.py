import pytest
import jwt
from uuid import uuid4
from app.core.tokens import create_access_token, SECRET_KEY
from app.core.tokens import verify_access_token


def test_create_access_token():

    user_id = uuid4()

    token = create_access_token(user_id)

    claims = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=["HS256"]
    )

    assert claims["sub"] == str(user_id)
    assert claims["token_type"] == "access"
    assert claims["exp"] - claims["iat"] == 900
    


def test_verify_access_token():
    user_id = uuid4()

    token = create_access_token(user_id)

    result = verify_access_token(token)

    assert result == user_id


def test_invalid_token():
    with pytest.raises(jwt.InvalidTokenError):
        verify_access_token("invalid-token")