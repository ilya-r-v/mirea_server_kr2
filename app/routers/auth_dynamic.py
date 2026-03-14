#5.3
import uuid
import time
from fastapi import APIRouter, Request, Response, HTTPException
from app.auth import sign_data, unsign_data
from app.config import SESSION_DURATION, RENEW_THRESHOLD
from itsdangerous import BadSignature

router = APIRouter()

fake_users_db = {"user": "pass321"}

@router.post("/login")
async def login(request: Request, response: Response):
    data = await request.json()
    username, password = data.get("username"), data.get("password")
    if not username or not password:
        raise HTTPException(400, "Username and password required")
    if fake_users_db.get(username) != password:
        raise HTTPException(401, "Invalid credentials")

    user_id = str(uuid.uuid4())
    timestamp = int(time.time())
    data_str = f"{user_id}.{timestamp}"
    signed = sign_data(data_str)
    response.set_cookie("session_token", signed, httponly=True, max_age=SESSION_DURATION)
    return {"message": "Logged in with timestamped cookie"}

@router.get("/profile")
async def profile(request: Request, response: Response):
    token = request.cookies.get("session_token")
    if not token:
        raise HTTPException(401, "Unauthorized")

    try:
        unsigned = unsign_data(token)
    except BadSignature:
        raise HTTPException(401, "Invalid session")

    parts = unsigned.split('.')
    if len(parts) != 2:
        raise HTTPException(401, "Invalid session format")
    user_id, timestamp_str = parts
    try:
        timestamp = int(timestamp_str)
    except ValueError:
        raise HTTPException(401, "Invalid timestamp")

    now = int(time.time())
    elapsed = now - timestamp

    if elapsed > SESSION_DURATION:
        raise HTTPException(401, "Session expired")

    if elapsed >= RENEW_THRESHOLD:
        new_timestamp = now
        new_data_str = f"{user_id}.{new_timestamp}"
        new_signed = sign_data(new_data_str)
        response.set_cookie("session_token", new_signed, httponly=True, max_age=SESSION_DURATION)

    return {"user_id": user_id, "message": "Profile data with dynamic session"}