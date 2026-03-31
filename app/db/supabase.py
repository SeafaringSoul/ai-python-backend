from supabase import create_client, Client
from app.core.config import settings
from app.core.logger import logger

_client: Client = None


def get_db() -> Client:
    global _client
    if _client is None:
        _client = create_client(settings.SUPABASE_URL, settings.SUPABASE_KEY)
        logger.info("Supabase client initialized")
    return _client
