from fastapi import APIRouter
from app.models.schemas import BatchNewsRequest
from app.services.news_service import batch_save_news
from app.core.response import success, error

router = APIRouter(tags=["news"])


@router.post("/news/batch")
def batch_news(request: BatchNewsRequest):
    if len(request.news) > 100:
        return error(400, "单次最多提交 100 条")
    result = batch_save_news(request.news)
    return success(result.dict())
