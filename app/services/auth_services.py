from app.schemas.auth import userRegister, userLogin, userResponse
from app.core.security import hash_password, verify_password


user_df={}

def register_user( user_data : userRegister)-> dict:
    
    if user_data.username in user_df:
        
        return {"error" : "use already existed"}
    
    # hashing the password 
    hash_pwd=hash_password(user_data.password)
    
    user_df[user_data.username]={
        "username" : user_data.username,
        "email" : user_data.email,
        "hashed_password" : hash_pwd
    }
    
    return {
        "message" : "user registered successfully",
        "username" :user_data.username,
        "email" : user_data.email,
    }
    
    
def login_user(login_data : userLogin ):
    hash_pwd = hash_password(login_data.password) 
    if not verify_password(login_data.password, userLogin[hash_pwd]) :
        return {"error": "Invalid credentials"}
    
        
    