from core.mail import create_mail_instance
from fastapi_mail import FastMail
from sqlalchemy.ext.asyncio import AsyncSession
from db.database import AsyncSessionFactory
from typing import AsyncGenerator,Annotated
from fastapi import Depends



async def get_mail() -> FastMail:
    return create_mail_instance()



async def get_session() -> AsyncGenerator[AsyncGenerator,None]:
    session = AsyncSessionFactory()
    try:
        yield session

    finally:
        await session.close()






