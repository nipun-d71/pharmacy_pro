from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from passlib.context import CryptContext
from database import get_db_connection

router = APIRouter(prefix="/auth", tags=["Auth"])

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


class LoginRequest(BaseModel):
    username: str
    password: str

@router.post("/login")
def login(data: LoginRequest):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT user_id, username, password_hash, role
        FROM users
        WHERE username = ?
    """, (data.username,))

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    if not user:
        raise HTTPException(status_code=401, detail="Invalid username or password")

    user_id, username, password_hash, role = user

    if not pwd_context.verify(data.password, password_hash):
        raise HTTPException(status_code=401, detail="Invalid username or password")

    return {
        "user": {
            "user_id": user_id,
            "username": username,
            "role": role
        }
    }
