# from sqlalchemy import create_engine
# from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy.ext.asyncio import AsyncSession,async_sessionmaker,create_async_engine
from sqlalchemy.orm import DeclarativeBase

# SQLALCHEMY_DATABASE_URL = "sqlite:///./blog.db"
SQLALCHEMY_DATABASE_URL = "sqlite+aiosqlite:///./blog.db"

# engine=create_engine( # for creating tables
#     SQLALCHEMY_DATABASE_URL,
#     connect_args={'check_same_thread':False}, ## only need to do for sqlalchemy as i do not allow multiple therads unlike postgres or fastalpi
# )
engine=create_async_engine( # for creating tables
    SQLALCHEMY_DATABASE_URL,
    connect_args={'check_same_thread':False}, ## only need to do for sqlalchemy as i do not allow multiple therads unlike postgres or fastalpi
)

# SessionLocal = sessionmaker(autocommit=False,autoflush = False,bind=engine)
AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

class Base(DeclarativeBase): # for creating tables
    pass

# def get_db(): # dependency for database session creation
#     with SessionLocal() as db:
#         yield db

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session


