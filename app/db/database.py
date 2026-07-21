import os
from collections.abc import AsyncGenerator
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import DeclarativeBase

# 1. Fetch DATABASE_URL from environment variables (Railway/Render)
#    or fall back to your local connection string when running locally.
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+asyncpg://postgres:mehedi@localhost:5432/todo"
)

# 2. Fix cloud database URL prefixes automatically (e.g. Railway's postgresql://)
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql+asyncpg://", 1)
elif DATABASE_URL.startswith("postgresql://") and not DATABASE_URL.startswith("postgresql+asyncpg://"):
    DATABASE_URL = DATABASE_URL.replace("postgresql://", "postgresql+asyncpg://", 1)

# 3. Create Async Engine
engine = create_async_engine(DATABASE_URL, echo=True)

# 4. Create Session factory
asyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

# 5. Base class for your SQLAlchemy ORM models (e.g., Todo)
class Base(DeclarativeBase):
    pass

# 6. Dependency generator for FastAPI endpoints
async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with asyncSessionLocal() as session:
        yield session