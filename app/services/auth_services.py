from app.schemas.auth import userRegister, userLogin,userResponse
from app.core.security import hash_password, verify_password
import uuid
from app.core.tokens import create_access_token
import sqlite3

user_df={}


def register_user( user_data : userRegister)-> dict:
    email= user_data.email.lower()
    
    if any(u["username"]== user_data.username for u in user_df.values()):
        
        return {"error" : "username already existed"}
    
    if email in user_df:
            return {"error" : "email already existed"}
        
    # hashing the password 
    hash_pwd=hash_password(user_data.password)    
    # 3. Generate a user ID
    user_id =uuid.uuid4()

    # 4. Store the user
    user_df[email]={
        "id": user_id,
        "username" : user_data.username,
        "email" : email,
        "hashed_password" : hash_pwd
    }
    
    # 5. Return safe user details
    return {
        "message" : "user registered successfully",
        "id": user_id,
        "username" :user_data.username,
        "email" : email
    }
    
def login_user(login_data :  userLogin)-> dict :
    
    user=user_df.get(login_data.email.lower())
    
    if not user or not verify_password(
        login_data.password,
        user["hashed_password"]):
        
        return {"error" : "Invalid credentials"}
    
    access_token=create_access_token(user["id"])    
    
    return {
        "id": user["id"],
        "username": user["username"],
        "email": user["email"],
        "access_token": access_token,
        "token_type": "bearer"
    }    
    
    