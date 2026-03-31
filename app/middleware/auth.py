from fastapi import Request
from fastapi.responses import JSONResponse
from app.db.supabase import get_db
from app.core.logger import logger


def _unauth(message: str) -> JSONResponse:
    return JSONResponse(
        status_code=401,
        content={"code": 401, "message": message, "data": None}
    )


async def api_key_auth(request: Request, call_next):
    skip_paths = ["/health", "/docs", "/openapi.json", "/redoc"]
    if request.url.path in skip_paths:
        return await call_next(request)

    api_key = request.headers.get("X-API-Key")
    if not api_key:
        return _unauth("缺少 X-API-Key")

    db = get_db()
    result = db.table("api_keys") \
        .select("id, name") \
        .eq("key", api_key) \
        .eq("is_active", True) \
        .execute()

    if not result.data:
        logger.warning(f"Invalid API key attempt: {api_key[:8]}...")
        return _unauth("无效的 API Key")

    request.state.api_key_name = result.data[0]["name"]
    logger.info(f"Authenticated: {result.data[0]['name']}")
    return await call_next(request)
