from sqlmodel import SQLModel, Field
from typing import Optional
import uuid
from datetime import datetime


class RefreshTokenBase(SQLModel):
    token: str = Field(unique=True, nullable=False)
    user_id: uuid.UUID = Field(foreign_key="user.id", nullable=False)
    expires_at: datetime = Field(nullable=False)
    revoked: bool = Field(default=False)


class RefreshToken(RefreshTokenBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)