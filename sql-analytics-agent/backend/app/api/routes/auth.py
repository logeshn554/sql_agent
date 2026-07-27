"""POST /api/auth/token endpoint to issue JWT tokens.

For simplicity this stub accepts a username and returns a signed token.
"""

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from datetime import datetime, timedelta
from jose import jwt

from ...config import settings

router = APIRouter()

class AuthRequest(BaseModel):
    username: str
    # In production you would also verify password

class AuthResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

@router.post("/token", response_model=AuthResponse)
def token_endpoint(request: AuthRequest):
    # Simple token payload
    to_encode = {"sub": request.username, "exp": datetime.utcnow() + timedelta(hours=12)}
    token = jwt.encode(to_encode, settings.jwt_secret_key, algorithm="HS256")
    return AuthResponse(access_token=token)
