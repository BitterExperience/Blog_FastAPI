from pydantic import BaseModel, EmailStr

class User(BaseModel):
    name: str = "Unknow"
    email: EmailStr = "Unknow"



