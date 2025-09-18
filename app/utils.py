from passlib.context import CryptContext
from datetime import datetime, timedelta
from typing import Union, Any
from jose import jwt, JWTError
from app.config import settings


password_context = CryptContext(schemes=["bcrypt"], deprecated="auto")




def get_hashed_password(password: str) -> str:
    return password_context.hash(password)




def verify_password(password: str, hashed_pass: str) -> bool:
    return password_context.verify(password, hashed_pass)




def _now_utc() -> datetime:
    return datetime.utcnow()




def create_token(subject: Union[str, Any], secret: str, expires_minutes: int) -> str:
    exp = _now_utc() + timedelta(minutes=expires_minutes)
    payload = {"exp": exp, "sub": str(subject)}
    return jwt.encode(payload, secret, algorithm=settings.algorithm)




def create_access_token(subject: Union[str, Any], expires_minutes: int | None = None) -> str:
    minutes = expires_minutes or settings.access_token_exp_minutes
    return create_token(subject, settings.jwt_secret_key, minutes)




def create_refresh_token(subject: Union[str, Any], expires_minutes: int | None = None) -> str:
    minutes = expires_minutes or settings.refresh_token_exp_minutes
    return create_token(subject, settings.jwt_refresh_secret_key, minutes)




def decode_token(token: str, secret: str) -> dict | None:
    try:
        payload = jwt.decode(token, secret, algorithms=[settings.algorithm])
        return payload
    except JWTError:
        return None




def verify_password_reset_token(token: str) -> Union[str, None]:
    payload = decode_token(token, settings.jwt_refresh_secret_key)
    return payload.get("sub") if payload else None