from datetime import datetime, UTC
import uuid

from fastapi import Depends, Header, HTTPException, status

from .database import db_cursor
from .schemas import LoginRequest, SignupRequest
from .security import create_access_token, decode_access_token, hash_password, verify_password


def create_user(payload: SignupRequest):
    with db_cursor() as cursor:
        existing = cursor.execute(
            "SELECT id FROM users WHERE LOWER(email) = LOWER(?)",
            (payload.email,),
        ).fetchone()
        if existing:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered.")

        user = {
            "id": str(uuid.uuid4()),
            "name": payload.name.strip(),
            "email": payload.email.strip().lower(),
            "password_hash": hash_password(payload.password),
            "is_admin": 0,
            "created_at": datetime.now(UTC).isoformat(),
        }
        cursor.execute(
            """
            INSERT INTO users (id, name, email, password_hash, is_admin, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                user["id"],
                user["name"],
                user["email"],
                user["password_hash"],
                user["is_admin"],
                user["created_at"],
            ),
        )
        return serialize_user(user)


def authenticate_user(payload: LoginRequest):
    with db_cursor() as cursor:
        row = cursor.execute(
            """
            SELECT id, name, email, password_hash, is_admin, created_at
            FROM users
            WHERE LOWER(email) = LOWER(?)
            """,
            (payload.email,),
        ).fetchone()

    if not row or not verify_password(payload.password, row["password_hash"]):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password.")
    return serialize_user(dict(row))


def serialize_user(row: dict):
    return {
        "id": row["id"],
        "name": row["name"],
        "email": row["email"],
        "is_admin": bool(row["is_admin"]),
        "created_at": datetime.fromisoformat(row["created_at"]),
    }


def build_auth_response(user: dict) -> dict:
    token = create_access_token(
        {
            "sub": user["id"],
            "email": user["email"],
            "is_admin": user["is_admin"],
        }
    )
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": user,
    }


def get_current_user(authorization: str = Header(default="")):
    scheme, _, token = authorization.partition(" ")
    if scheme.lower() != "bearer" or not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing bearer token.")

    payload = decode_access_token(token)
    user_id = payload.get("sub")
    if not user_id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token payload.")

    with db_cursor() as cursor:
        row = cursor.execute(
            "SELECT id, name, email, is_admin, created_at FROM users WHERE id = ?",
            (user_id,),
        ).fetchone()

    if not row:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")

    return serialize_user(dict(row))


CurrentUser = Depends(get_current_user)
