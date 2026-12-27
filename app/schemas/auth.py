from pydantic import BaseModel, Field, EmailStr
import uuid
from typing import Literal


# help 
class userRegister(BaseModel):
    username : str = Field(min_length=4, max_length=20)
    email : EmailStr
    password : str =Field(min_length=8, max_length=64)
    
class userLogin(BaseModel):
    email : EmailStr
    password : str = Field(min_length=8, max_length=64)

class userResponse(BaseModel):
    id : uuid.UUID
    username : str
    email : EmailStr

class loginResponse(userResponse):
    access_token: str
    token_type: Literal["bearer"]
