from apscheduler.schedulers.asyncio import AsyncIOScheduler
from app.db.supabase import get_db
from app.services.summarizer import generate_news_summary, generate_paper_summary
from app.core.logger import logger

scheduler = AsyncIOScheduler()


async def process_news_summaries():
    db = get_db()
    try:
        result = db.table("news") \
            .select("id, title, content") \
            .is_("summary", "null") \
            .neq("content", "") \
            .limit(10) \
            .execute()

        if not result.data:
            return

        logger.info(f"Processing {len(result.data)} news summaries")
        success_count = 0

        for item in result.data:
            try:
                summary_data = generate_news_summary(
                    item["title"], item["content"]
                )
                if not summary_data:
                    continue

                update_data = {}
                if summary_data.get("English summary"):
                    update_data["summary"] = (
                        summary_data["English summary"] +
                        "\n\n" +
                        summary_data.get("Chinese summary", "")
                    )
                if summary_data.get("category"):
                    update_data["category"] = summary_data["category"]
                if summary_data.get("tags"):
                    update_data["tags"] = summary_data["tags"]
                if summary_data.get("entities"):
                    update_data["entities"] = summary_data["entities"]

                if update_data:
                    db.table("news").update(update_data).eq("id", item["id"]).execute()
                    success_count += 1

            except Exception as e:
                logger.error(f"Failed to summarize news {item['id']}: {str(e)}")

        logger.info(f"News summaries done: {success_count}/{len(result.data)}")

    except Exception as e:
        logger.error(f"News summary worker error: {str(e)}")


async def process_paper_summaries():
    db = get_db()
    try:
        result = db.table("papers") \
            .select("id, title, abstract") \
            .is_("summary", "null") \
            .neq("abstract", "") \
            .limit(10) \
            .execute()

        if not result.data:
            return

        logger.info(f"Processing {len(result.data)} paper summaries")
        success_count = 0

        for item in result.data:
            try:
                summary_data = generate_paper_summary(
                    item["title"], item["abstract"]
                )
                if not summary_data:
                    continue

                update_data = {}
                if summary_data.get("English summary"):
                    update_data["summary"] = (
                        summary_data["English summary"] +
                        "\n\n" +
                        summary_data.get("Chinese summary", "")
                    )
                if summary_data.get("tags"):
                    update_data["tags"] = summary_data["tags"]

                if update_data:
                    db.table("papers").update(update_data).eq("id", item["id"]).execute()
                    success_count += 1

            except Exception as e:
                logger.error(f"Failed to summarize paper {item['id']}: {str(e)}")

        logger.info(f"Paper summaries done: {success_count}/{len(result.data)}")

    except Exception as e:
        logger.error(f"Paper summary worker error: {str(e)}")


def start_scheduler():
    scheduler.add_job(
        process_news_summaries,
        "interval",
        minutes=5,
        id="news_summary_worker"
    )
    scheduler.add_job(
        process_paper_summaries,
        "interval",
        minutes=5,
        id="paper_summary_worker"
    )
    scheduler.start()
    logger.info("Scheduler started")
