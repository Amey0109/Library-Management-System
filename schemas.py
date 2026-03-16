from pydantic import BaseModel, EmailStr, validator
from datetime import date

class Login(BaseModel):
    email: str
    password: str

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: str

    @validator("role")
    def validate_role(cls, v):
        if v not in ["user","librarian"]:
            raise ValueError("Invalid role")
        return v


class BookCreate(BaseModel):
    title: str
    author: str
    genre: str


class BorrowBook(BaseModel):
    user_id: int
    book_id: int