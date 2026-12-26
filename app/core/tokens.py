import os 
import jwt
from datetime import datetime,timedelta, timezone
from uuid import uuid4
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
if not SECRET_KEY:
    raise RuntimeError("SECRET_KEY is not set")
ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")

ATM= int(os.getenv("ACCESS_TOKEN_MINUTES","15"))
 
def create_access_token(user_id : uuid4)->str : 
    
    now=datetime.now(timezone.utc)
    
    payload = {
        "sub": str(user_id),
        "iat": now,
        "exp": now + timedelta(minutes=ATM),
        "token_type": "access"
    }

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )