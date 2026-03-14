from pydantic import BaseModel, EmailStr, Field, validator
from typing import Optional

#3.1
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    age: Optional[int] = Field(None, gt=0)
    is_subscribed: Optional[bool] = False

#5.4
class CommonHeaders(BaseModel):
    user_agent: str = Field(..., alias="User-Agent")
    accept_language: str = Field(..., alias="Accept-Language")

    @validator("accept_language")
    def validate_accept_language(cls, v):
        if not v or len(v) < 2:
            raise ValueError("Accept-Language header is too short")
        return v