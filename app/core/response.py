from fastapi.responses import JSONResponse


def success(data=None):
    return {"code": 200, "message": "success", "data": data}


def error(code: int, message: str):
    return JSONResponse(
        status_code=code,
        content={"code": code, "message": message, "data": None}
    )
