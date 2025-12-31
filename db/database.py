from sqlalchemy.ext.asyncio import AsyncSession,create_async_engine
from sqlalchemy.orm import declarative_base,sessionmaker
from settings import settings


# 创建异步引擎
async_engine = create_async_engine(
    settings.ASYNC_DATABASE_URI,
    echo = False,
)

# 创建ORM基类
Base = declarative_base()


# 创建异步会话类
AsyncSessionFactory = sessionmaker(
    bind = async_engine,
    expire_on_commit = False,
    class_ = AsyncSession,

)

from models import user