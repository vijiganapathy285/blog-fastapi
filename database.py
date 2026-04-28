import os

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import declarative_base


DATABASE_URL = os.getenv("DATABASE_URL")

print("🚀 DATABASE_URL FROM ENV =", DATABASE_URL)

if not DATABASE_URL:
    raise ValueError("❌ DATABASE_URL is not set!")

engine = create_async_engine(DATABASE_URL, echo=False, future=True)
SessionLocal = async_sessionmaker(
    bind=engine, class_=AsyncSession, autocommit=False, autoflush=False
)
Base = declarative_base()
