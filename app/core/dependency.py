from fastapi import Depends, HTTPException, status
from fastapi.security import (HTTPBearer, HTTPAuthorizationCredentials)

from jwt.exceptions import InvalidTokenError

from app.core.tokens import verify_access_token
from app.services.auth_services import user_df

security = HTTPBearer(auto_error=False)


def _unauthorized(detail: str = "Could not validate credentials") -> HTTPException:
    return HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail=detail,
        headers={"WWW-Authenticate": "Bearer"},
    )


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(security),
) -> dict:
    # 1. Check Authorization: Bearer <token> header
    if credentials is None or credentials.scheme.lower() != "bearer":
        raise _unauthorized("Not authenticated")

    # 2. Verify and decode the JWT
    try:
        user_id = verify_access_token(credentials.credentials)
    except InvalidTokenError:
        raise _unauthorized("Invalid or expired token")

    # 3. Look up user in user_df (keyed by email, so match by id)
    user = next((u for u in user_df.values() if u["id"] == user_id), None)
    if user is None:
        raise _unauthorized("User not found")

    # 4. Return safe user fields (never hashed_password)
    return {
        "id": user["id"],
        "username": user["username"],
        "email": user["email"],
    }
    
            