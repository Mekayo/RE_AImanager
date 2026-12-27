import os 
import jwt
from datetime import datetime,timedelta, timezone
from uuid import UUID
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
if not SECRET_KEY:
    raise RuntimeError("SECRET_KEY is not set")
ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")

ACCESS_TOKEN_MINUTES= int(os.getenv("ACCESS_TOKEN_MINUTES","15"))
 
def create_access_token(user_id : UUID)->str : 
    
    now=datetime.now(timezone.utc)
    
    payload = {
        "sub": str(user_id),
        "iat": now,
        "exp": now + timedelta(minutes=ACCESS_TOKEN_MINUTES),
        "token_type": "access"
    }

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )
    
def verify_access_token(token : str )->UUID:
    
    claims =jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM],
        options={
            "require" : ["sub", "iat", "exp", "token_type"],
        }
    )
    if claims["token_type"]!="access":
        raise jwt.InvalidTokenError("Expected an acces token")
    
    try :
        return UUID(claims["sub"])
    except ValueError as e:
        raise jwt.InvalidTokenError("Invalid user Id ") from e


        