from click import echo
from app.core.config import settings

from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine, AsyncSession

# Make sure to use the async driver (e.g., postgresql+asyncpg://...)
DATABASE_URL = "postgresql+asyncpg://postgres:mehedi@localhost/todo"

engine = create_async_engine(DATABASE_URL, echo=True)
asyncSessionLocal=async_sessionmaker(
    bind=engine,
    expire_on_commit=False
)
async def get_db():
    async with asyncSessionLocal() as session:
        yield session