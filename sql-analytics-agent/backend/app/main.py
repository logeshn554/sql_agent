"""FastAPI entry point for the AI-Powered SQL Analytics Agent.

- Includes router registration for auth, query, schema, and history endpoints.
- Applies JWT auth middleware and request logging.
- Reads configuration from `backend/app/config.py`.
"""

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config import Settings
from .api.routes import auth, query, schema, history
from .api.middleware.auth_middleware import JWTAuthMiddleware
from .api.middleware.logging_middleware import LoggingMiddleware

settings = Settings()

app = FastAPI(title="SQL Analytics Agent", version="0.1.0")

# CORS (allow frontend dev server)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Custom middlewares
app.add_middleware(LoggingMiddleware)
app.add_middleware(JWTAuthMiddleware, exempt_paths=["/api/auth/token", "/openapi.json", "/docs", "/redoc"])

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(query.router, prefix="/api", tags=["query"])
app.include_router(schema.router, prefix="/api", tags=["schema"])
app.include_router(history.router, prefix="/api", tags=["history"])

if __name__ == "__main__":
    uvicorn.run("backend.app.main:app", host="0.0.0.0", port=8000, reload=True)
