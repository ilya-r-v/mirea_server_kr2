#5.2
import uuid
from fastapi import APIRouter, Request, Response, HTTPException
from app.auth import sign_data, unsign_data
from itsdangerous import BadSignature

router = APIRouter()

fake_users_db = {"user": "pass321"}

@router.post("/login_v2")
async def login_v2(request: Request, response: Response):
    data = await request.json()
    username, password = data.get("username"), data.get("password")
    if not username or not password:
        raise HTTPException(400, "Username and password required")
    if fake_users_db.get(username) != password:
        raise HTTPException(401, "Invalid credentials")

    user_id = str(uuid.uuid4())
    signed = sign_data(user_id)
    response.set_cookie("session_token_v2", signed, httponly=True, max_age=300)
    return {"message": "Logged in with signed cookie"}

@router.get("/profile_v2")
async def profile_v2(request: Request):
    token = request.cookies.get("session_token_v2")
    if not token:
        raise HTTPException(401, "Unauthorized")
    try:
        user_id = unsign_data(token)
    except BadSignature:
        raise HTTPException(401, "Invalid session")
    return {"user_id": user_id, "message": "Profile data from signed cookie"}