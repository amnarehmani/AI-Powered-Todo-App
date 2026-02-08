from typing import AsyncGenerator
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.ext.asyncio import create_async_engine
from contextlib import asynccontextmanager
from fastapi import Depends
from ..config.settings import settings


# Create the async database engine
# For SQLite, we'll use aiosqlite as the async driver
updated_database_url = settings.database_url
if settings.database_url.startswith("sqlite"):
    # Update the database URL to use aiosqlite driver
    updated_database_url = settings.database_url.replace("sqlite:///", "sqlite+aiosqlite:///")

async_engine = create_async_engine(
    updated_database_url,
    echo=settings.db_echo,  # Set to True to see SQL queries in logs
    pool_pre_ping=True,  # Verify connections before using them
    pool_recycle=300,  # Recycle connections after 5 minutes
)


async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    """
    Get a database session for use with dependency injection in FastAPI.
    """
    async with AsyncSession(async_engine) as session:
        yield session


# Create a dependency that can be used with FastAPI
db_session_dependency = Depends(get_db_session)