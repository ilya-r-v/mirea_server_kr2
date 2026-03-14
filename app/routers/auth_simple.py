#5.1
import uuid
from fastapi import APIRouter, Request, Response, HTTPException

router = APIRouter()

fake_users_db = {"user": "pass321"}
session_store = {}

@router.post("/login_v1")
async def login_v1(request: Request, response: Response):
    data = await request.json()
    username, password = data.get("username"), data.get("password")
    if not username or not password:
        raise HTTPException(400, "Username and password required")
    if fake_users_db.get(username) != password:
        raise HTTPException(401, "Invalid credentials")

    token = str(uuid.uuid4())
    session_store[token] = username
    response.set_cookie("session_token", token, httponly=True, max_age=300)
    return {"message": "Logged in"}

@router.get("/user_v1")
async def user_v1(request: Request):
    token = request.cookies.get("session_token")
    if not token or token not in session_store:
        raise HTTPException(401, "Unauthorized")
    return {"username": session_store[token], "profile": "User info from simple auth"}