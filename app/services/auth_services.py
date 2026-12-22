from app.schemas.auth import userRegister, userLogin, userResponse
from app.core.security import hash_password, verify_password


next_user_id = 1
user_df={}

def register_user( user_data : userRegister)-> dict:
    global next_user_id
    
    if any(u["username"]== user_df.username for u in user_df.values()):
        
        return {"error" : "username already existed"}
    
    # hashing the password 
    hash_pwd=hash_password(user_data.password)
    
    # 3. Generate a user ID
    user_id = next_user_id
    next_user_id+=1
    
    # 4. Store the user
    user_df[user_data.email]={
        "id": user_id,
        "username" : user_data.username,
        "email" : user_data.email,
        "hashed_password" : hash_pwd
    }
    
    # 5. Return safe user details
    return {
        "message" : "user registered successfully",
        "username" :user_data.username,
        "email" : user_data.email,
    }
    
def login_user(login_data :  userLogin)-> dict :
    user=user_df.get(login_data.email)
    
    if not user or not verify_password(login_data.password,user["hashed_password"]):
        return {"error" : "Invalid credentials"}
    
    return {
        "message": "login successful",
        "id": user["id"],
        "username": user["username"],
        "email": user["email"],
    }    
    