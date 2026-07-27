"""Authentication dependencies for FastAPI routes.

Provides:
- `get_current_user` dependency that extracts and verifies a JWT token.
- Placeholder `User` Pydantic model.
"""

from fastapi import Depends, HTTPException, Security
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt
from pydantic import BaseModel
from .config import settings

security = HTTPBearer()

class User(BaseModel):
    username: str
    # Extend with more fields as needed

def verify_token(token: str) -> User:
    try:
        payload = jwt.decode(token, settings.jwt_secret_key, algorithms=["HS256"])
        username: str = payload.get("sub")
        if username is None:
            raise JWTError()
        return User(username=username)
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")

async def get_current_user(credentials: HTTPAuthorizationCredentials = Security(security)) -> User:
    return verify_token(credentials.credentials)
