from pydantic import BaseModel, Field, EmailStr


# help 
class userRegister(BaseModel):
    id : int 
    username : str = Field(min_length=4, max_length=20)
    email : EmailStr
    password : str =Field(min_length=8, max_length=64)
    
class userLogin(BaseModel):
    email : EmailStr
    password : str = Field(min_length=8, max_length=64)

class userResponse(BaseModel):
    id : int
    name : str
    email : EmailStr
    