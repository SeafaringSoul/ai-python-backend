from pydantic import BaseModel, Field
from typing import Optional


class NewsItem(BaseModel):
    title: str
    url: str
    source: str = ""
    content: str = ""
    summary: str = ""
    category: str = ""
    tags: list[str] = []
    entities: list[dict] = []
    published_at: str = ""
    raw_data: dict = {}


class BatchNewsRequest(BaseModel):
    news: list[NewsItem] = Field(..., min_length=1, max_length=100)


class PaperItem(BaseModel):
    title: str
    url: str
    source_id: str = ""
    source: str = ""
    authors: list[str] = []
    abstract: str = ""
    summary: str = ""
    tags: list[str] = []
    entities: list[dict] = []
    published_at: str = ""
    raw_data: dict = {}


class BatchPapersRequest(BaseModel):
    papers: list[PaperItem] = Field(..., min_length=1, max_length=100)


class BatchResponse(BaseModel):
    inserted: int
    skipped: int
    total: int
