import uuid

from sqlalchemy import Column, String, text
from sqlalchemy.dialects.postgresql import UUID
from sqlmodel import Field, SQLModel


class User(SQLModel, table=True):
    __tablename__: str = "users"

    id: uuid.UUID = Field(
        sa_column=Column(UUID(as_uuid=True), primary_key=True, nullable=False, server_default=text("uuidv7()"))
    )

    email: str = Field(sa_column=Column(String(255), nullable=False, unique=True))

    password: str = Field(sa_column=Column(String(255), nullable=False))
