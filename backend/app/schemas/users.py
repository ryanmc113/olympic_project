from pydantic import BaseModel, EmailStr, field_validator
from typing import Optional
import string


class UserCreate(BaseModel):
    # id: int
    first_name: str
    last_name: str
    email: str
    username: str
    password: str

    @field_validator("password")
    @classmethod
    def password_strong(cls, value: str) -> str:
        if len(value) < 8:
            raise ValueError("Password must be at least 8 characters long.")
        has_upper = False
        has_lower = False
        has_digit = False
        has_special = False
        for c in value:
            if c.isupper():
                has_upper = True
            elif c.islower():
                has_lower = True
            elif c.isdigit():
                has_digit = True
            elif c in string.punctuation:
                has_special = True

            # Optional optimization: exit early if all are True
            if has_upper and has_lower and has_digit and has_special:
                break

        if not has_upper:
            raise ValueError("Password must include at least one uppercase letter.")
        if not has_lower:
            raise ValueError("Password must include at least one lowercase letter.")
        if not has_digit:
            raise ValueError("Password must include at least one digit.")
        if not has_special:
            raise ValueError("Password must include at least one special character.")

        return value


class UserUpdate(BaseModel):
    first_name: Optional[str]
    last_name: Optional[str]
    email: Optional[str]


class UserOut(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str
    username: str

    class Config:
        orm_mode = True
        from_attributes = True
