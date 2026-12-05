from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="CareerChoice API foundation. Protected product routes will be added after authentication is configured.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
    allow_headers=["Authorization", "Content-Type"],
)


@app.get("/", tags=["system"])
async def root():
    return {"name": settings.app_name, "status": "starter", "docs": "/docs"}


@app.get("/api/v1/health", tags=["system"])
async def health():
    return {"status": "ok", "service": "careerchoice-api", "environment": settings.app_env}
