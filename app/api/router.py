from fastapi import APIRouter
from app.api.v1 import news, papers, health

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(news.router, prefix="/api/v1")
api_router.include_router(papers.router, prefix="/api/v1")
