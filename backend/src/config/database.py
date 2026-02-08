from sqlalchemy.ext.asyncio import create_async_engine
from ..config.settings import settings


# Create the async database engine
# For SQLite, we'll use aiosqlite as the async driver
database_url = settings.database_url
if settings.database_url.startswith("sqlite"):
    # Update the database URL to use aiosqlite driver
    database_url = settings.database_url.replace("sqlite:///", "sqlite+aiosqlite:///")

async_engine = create_async_engine(
    database_url,
    echo=settings.db_echo,  # Set to True to see SQL queries in logs
    pool_pre_ping=True,  # Verify connections before using them
    pool_recycle=300,  # Recycle connections after 5 minutes
)