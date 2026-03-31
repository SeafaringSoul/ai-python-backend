from app.db.supabase import get_db
from app.models.schemas import NewsItem, BatchResponse
from app.core.logger import logger


def batch_save_news(news_list: list[NewsItem]) -> BatchResponse:
    db = get_db()
    inserted = 0
    skipped = 0

    for item in news_list:
        try:
            exists = db.table("news") \
                .select("id") \
                .eq("url", item.url) \
                .execute()

            if exists.data:
                skipped += 1
                continue

            data = {
                "title": item.title,
                "url": item.url,
                "source": item.source or None,
                "content": item.content or None,
                "summary": item.summary or None,
                "category": item.category or None,
                "tags": item.tags or [],
                "entities": item.entities or [],
                "raw_data": item.raw_data or {},
            }

            if item.published_at:
                data["published_at"] = item.published_at

            db.table("news").insert(data).execute()
            inserted += 1
            logger.info(f"News inserted: {item.title[:50]}")

        except Exception as e:
            logger.error(f"Failed to insert news: {item.url} - {str(e)}")
            skipped += 1

    return BatchResponse(inserted=inserted, skipped=skipped, total=len(news_list))
