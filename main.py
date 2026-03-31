from fastapi import FastAPI
from starlette.middleware.base import BaseHTTPMiddleware
from app.api.router import api_router
from app.core.config import settings
from app.core.logger import logger
from app.worker.scheduler import start_scheduler
from app.middleware.auth import api_key_auth
from app.middleware.logger import log_requests

app = FastAPI(
    title="AI Community Python Backend",
    version="1.0.0",
    description="S2 AI 动态数据接收和处理服务"
)

app.add_middleware(BaseHTTPMiddleware, dispatch=log_requests)
app.add_middleware(BaseHTTPMiddleware, dispatch=api_key_auth)

app.include_router(api_router)


@app.on_event("startup")
async def startup():
    logger.info(f"Server starting on port {settings.PORT}")
    logger.info(f"Environment: {settings.APP_ENV}")
    start_scheduler()


@app.on_event("shutdown")
async def shutdown():
    logger.info("Server shutting down")
