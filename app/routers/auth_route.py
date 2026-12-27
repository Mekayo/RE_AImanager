from fastapi import HTTPException, APIRouter, status

from app.schemas.auth import userResponse, userLogin, userRegister,loginResponse
from app.services.auth_services import register_user, login_user

from fastapi import Depends
from app.core.dependency import get_current_user


router= APIRouter(prefix="/auth",tags=["Authentication"])

@router.post(
    "/register",
    response_model=userResponse,
    status_code=status.HTTP_201_CREATED
            )
def register(user_data : userRegister):
    
    result = register_user(user_data)

    if "error" in result:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=result["error"]
        )

    return result


@router.post(
    "/login",
    response_model=loginResponse,
    status_code=status.HTTP_200_OK
)
def login(login_data: userLogin):
    result = login_user(login_data)
    
    if "error" in result:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED
            ,detail=result["error"]
        )
    return result

@router.get("/me", response_model=userResponse)
def get_me(current_user : dict =Depends(get_current_user)):
    return current_user