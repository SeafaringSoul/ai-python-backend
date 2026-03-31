from fastapi import APIRouter
from app.models.schemas import BatchPapersRequest
from app.services.papers_service import batch_save_papers
from app.core.response import success, error

router = APIRouter(tags=["papers"])


@router.post("/papers/batch")
def batch_papers(request: BatchPapersRequest):
    if len(request.papers) > 100:
        return error(400, "单次最多提交 100 条")
    result = batch_save_papers(request.papers)
    return success(result.dict())
