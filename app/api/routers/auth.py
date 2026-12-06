from fastapi import APIRouter, Response, HTTPException, Depends, status, Request

from app.api.dependencies import get_user_services
from app.schemas.user import RegisterData, LoginData

from app.services.user import UserServices
from app.core.token import create_refresh_token, create_access_token
from app.services.user import EmailAlreadyExists, InvalidCredentials

from app.services.token import creation_new_tokens


router = APIRouter()

@router.post("/api/registration")
def registration(response: Response, data: RegisterData, user_services: UserServices = Depends(get_user_services)):
    try:
        user_id = user_services.register_user(data.email, data.password)
    except EmailAlreadyExists as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))

    refresh_token = create_refresh_token(data={"sub": str(user_id)})
    access_token = create_access_token(data={"sub": str(user_id)})

    response.set_cookie(
        key="refresh_token",
        value=refresh_token,
        httponly=True,   # Защита от JS
        secure=True,     # Только HTTPS
        samesite="lax",
        max_age=30 * 24 * 60 * 60 # 30 дней
    )
    return {"access_token": access_token,
            "token_type": "bearer"
            }


@router.post("/api/login")
def login(response: Response, data: LoginData, user_services: UserServices = Depends(get_user_services)):
    try:
        user_id = user_services.login_user(email=data.email, password=data.password)
    except InvalidCredentials as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))

    refresh_token = create_refresh_token(data={"sub": str(user_id)})
    access_token = create_access_token(data={"sub": str(user_id)})

    # Отправляем Refresh Token в HttpOnly Cookie
    response.set_cookie(
        key="refresh_token",
        value=refresh_token,
        httponly=True,  # <-- JavaScript не увидит
        secure=True,    # <-- Только по HTTPS (обязательно для продакшена)
        samesite="lax", # <-- Защита от CSRF
        max_age=30 * 24 * 60 * 60 # 30 дней
    )

    return {"access_token": access_token}


@router.post("/refresh/token/validation")
def refresh_token_validation(request: Request, response: Response) -> dict:
    refresh_token = request.cookies.get("refresh_token")
    if not refresh_token:
        raise HTTPException(status_code=401, detail="Нет Refresh Token")

    try:
        new_tokens = creation_new_tokens(refresh_token)

        response.set_cookie(
            key="refresh_token",
            value=new_tokens["refresh_token"],
            httponly=True,
            secure=True,
            samesite="lax",
            max_age=30 * 24 * 60 * 60
        )
        return {"access_token": new_tokens["access_token"], "token_type": "bearer"}
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))
