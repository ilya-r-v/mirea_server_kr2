#5.4
from fastapi import APIRouter, Depends, Response
from datetime import datetime
from app.models import CommonHeaders

router = APIRouter()

@router.get("/headers")
async def get_headers(headers: CommonHeaders = Depends()):
    return {
        "User-Agent": headers.user_agent,
        "Accept-Language": headers.accept_language
    }

@router.get("/info")
async def info_headers(response: Response, headers: CommonHeaders = Depends()):
    response.headers["X-Server-Time"] = datetime.utcnow().isoformat() + "Z"
    return {
        "message": "Ваши заголовки успешно обработаны",
        "headers": {
            "User-Agent": headers.user_agent,
            "Accept-Language": headers.accept_language
        }
    }