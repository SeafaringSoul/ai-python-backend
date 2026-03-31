from app.db.supabase import get_db
from app.models.schemas import PaperItem, BatchResponse
from app.core.logger import logger


def batch_save_papers(papers_list: list[PaperItem]) -> BatchResponse:
    db = get_db()
    inserted = 0
    skipped = 0

    for item in papers_list:
        try:
            exists = db.table("papers") \
                .select("id") \
                .eq("url", item.url) \
                .execute()

            if exists.data:
                skipped += 1
                continue

            data = {
                "title": item.title,
                "url": item.url,
                "source_id": item.source_id or None,
                "source": item.source or None,
                "authors": item.authors or [],
                "abstract": item.abstract or None,
                "summary": item.summary or None,
                "tags": item.tags or [],
                "entities": item.entities or [],
                "raw_data": item.raw_data or {},
            }

            if item.published_at:
                data["published_at"] = item.published_at

            db.table("papers").insert(data).execute()
            inserted += 1
            logger.info(f"Paper inserted: {item.title[:50]}")

        except Exception as e:
            logger.error(f"Failed to insert paper: {item.url} - {str(e)}")
            skipped += 1

    return BatchResponse(inserted=inserted, skipped=skipped, total=len(papers_list))
