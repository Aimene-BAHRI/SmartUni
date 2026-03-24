from datetime import timedelta

import redis as redis_client
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session

from ..config import get_settings
from ..dependencies import (
    create_access_token,
    get_current_user,
    get_db,
    get_password_hash,
    verify_password,
)
from ..models import RoleEnum, User
from ..schemas import Token, UserCreate, UserInDB

router = APIRouter(prefix="/auth", tags=["auth"])
settings = get_settings()

# Redis client for refresh-token blocklist
_redis = redis_client.from_url(settings.redis_url, decode_responses=True)


class RefreshRequest(BaseModel):
    refresh_token: str


@router.post("/register", response_model=UserInDB, status_code=status.HTTP_201_CREATED)
def register(payload: UserCreate, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == payload.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")

    user = User(
        name=payload.name,
        email=payload.email,
        role=RoleEnum(payload.role.value),
        phone=payload.phone,
        password_hash=get_password_hash(payload.password),
    )
    import uuid
    user.id = str(uuid.uuid4())
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@router.post("/login", response_model=Token)
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == form.username).first()
    if not user or not verify_password(form.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = create_access_token(
        {"sub": user.id, "role": user.role.value},
        timedelta(minutes=settings.jwt_access_token_expires_minutes),
    )
    refresh_token = create_access_token(
        {"sub": user.id, "type": "refresh"},
        timedelta(days=settings.jwt_refresh_token_expires_days),
    )
    return Token(access_token=access_token, refresh_token=refresh_token)


@router.post("/refresh", response_model=Token)
def refresh(payload: RefreshRequest, db: Session = Depends(get_db)):
    from jose import JWTError, jwt

    blocked = _redis.get(f"blocklist:{payload.refresh_token}")
    if blocked:
        raise HTTPException(status_code=401, detail="Refresh token has been revoked")

    try:
        data = jwt.decode(
            payload.refresh_token,
            settings.jwt_secret_key,
            algorithms=[settings.jwt_algorithm],
        )
        if data.get("type") != "refresh":
            raise ValueError
        user_id: str = data["sub"]
    except (JWTError, ValueError, KeyError):
        raise HTTPException(status_code=401, detail="Invalid refresh token")

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    access_token = create_access_token(
        {"sub": user.id, "role": user.role.value},
        timedelta(minutes=settings.jwt_access_token_expires_minutes),
    )
    new_refresh = create_access_token(
        {"sub": user.id, "type": "refresh"},
        timedelta(days=settings.jwt_refresh_token_expires_days),
    )
    # Invalidate the used refresh token
    _redis.setex(
        f"blocklist:{payload.refresh_token}",
        timedelta(days=settings.jwt_refresh_token_expires_days),
        "1",
    )
    return Token(access_token=access_token, refresh_token=new_refresh)


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
def logout(payload: RefreshRequest, current_user: User = Depends(get_current_user)):
    _redis.setex(
        f"blocklist:{payload.refresh_token}",
        timedelta(days=settings.jwt_refresh_token_expires_days),
        "1",
    )
