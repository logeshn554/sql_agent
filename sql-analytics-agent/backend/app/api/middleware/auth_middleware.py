"""Simple JWT authentication middleware for FastAPI.

It validates JWT on all routes except those listed in `exempt_paths`.
"""

from fastapi import Request, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware
from jose import JWTError, jwt
from ...config import settings

class JWTAuthMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, exempt_paths: list | None = None):
        super().__init__(app)
        self.exempt_paths = exempt_paths or []

    async def dispatch(self, request: Request, call_next):
        if request.url.path in self.exempt_paths:
            return await call_next(request)
        token = request.headers.get("Authorization")
        if not token or not token.startswith("Bearer "):
            raise HTTPException(status_code=401, detail="Missing Authorization header")
        token = token[7:]
        try:
            payload = jwt.decode(token, settings.jwt_secret_key, algorithms=["HS256"])
            request.state.user = payload  # store payload for downstream use
        except JWTError:
            raise HTTPException(status_code=401, detail="Invalid token")
        return await call_next(request)
