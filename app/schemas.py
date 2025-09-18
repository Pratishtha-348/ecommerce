from pydantic import BaseModel, EmailStr
from typing import Optional


class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str


class RequestDetails(BaseModel):
    email: EmailStr
    password: str


class TokenSchema(BaseModel):
    username: str
    email: EmailStr
    access_token: str
    refresh_token: str


class ChangePassword(BaseModel):
    email: EmailStr
    old_password: str
    new_password: str


class PasswordResetRequest(BaseModel):
    email: EmailStr


class PasswordResetConfirm(BaseModel):
    token: str
    new_password: str