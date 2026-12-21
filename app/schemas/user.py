from pydantic import BaseModel, EmailStr, Field
from typing import Annotated
from concurrent.futures import ThreadPoolExecutor, as_completed

class User(BaseModel):
    username: Annotated[str, Field(min_length=3, max_length=32)]
    email: EmailStr
    hashed_password: Annotated[str, Field(min_length=8, max_length=32)]
    is_admin = bool


class UserRead(BaseModel):
    ...



