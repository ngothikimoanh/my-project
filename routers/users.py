from fastapi import APIRouter, Body
from pwdlib import PasswordHash
from pydantic import EmailStr

from dependencies.database import SessionDep
from models.user import User

router = APIRouter(prefix="/users", tags=["users"])

password_hash = PasswordHash.recommended()


def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)


def get_password_hash(password):
    return password_hash.hash(password)


@router.post("/register")
async def register(session: SessionDep, email: EmailStr = Body(), password: str = Body()) -> User:
    hash_password = get_password_hash(password)

    user = User(email=email, password=hash_password)

    session.add(user)
    await session.commit()
    await session.refresh(user)

    return user
