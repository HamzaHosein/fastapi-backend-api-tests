from fastapi import Header, HTTPException
from sqlalchemy.orm import Session
from .models import User

# In-memory token store (fine for a portfolio project)
TOKENS: dict[str, int] = {}

def issue_token(user_id: int) -> str:
    token = f"token_{user_id}"
    TOKENS[token] = user_id
    return token

def get_current_user(db: Session, authorization: str | None = Header(default=None)) -> User:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")

    token = authorization.split(" ", 1)[1]
    user_id = TOKENS.get(token)
    if not user_id:
        raise HTTPException(status_code=401, detail="Invalid token")

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return user
