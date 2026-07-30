from pydantic import BaseModel, EmailStr
from datetime import datetime


# ==========================
# User Schemas
# ==========================

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    username: str
    password: str


class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: str

    class Config:
        from_attributes = True


# ==========================
# Token Schema
# ==========================

class Token(BaseModel):
    access_token: str
    token_type: str


# ==========================
# Document Schemas
# ==========================

class DocumentResponse(BaseModel):
    id: int
    filename: str
    original_name: str
    file_type: str
    file_size: int
    upload_time: datetime
    owner_id: int

    class Config:
        from_attributes = True