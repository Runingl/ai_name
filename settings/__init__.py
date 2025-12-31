from pydantic import BaseModel,ConfigDict
from functools import lru_cache
from datetime import timedelta



class Settings(BaseModel):

    model_config = ConfigDict(
        env_file = ".env", 
        env_file_encoding = "utf-8", 
        case_sensitive=False
    )

    #数据库URL
    ASYNC_DATABASE_URI: str = "sqlite+aiosqlite:///AI_Logo"


    # JWT配置
    JWT_SECRET_KEY: str = "dhdkhdkfifiddlskn-32bytes-secure-key"
    JWT_ACCESS_TOKEN_EXPIRES:timedelta = timedelta(minutes=30)  # 访问令牌有效期
    JWT_REFRESH_TOKEN_EXPIRES:timedelta = timedelta(days=7)  



    #邮件配置
    MAIL_USERNAME: str = "2563971049@qq.com"
    MAIL_PORT: int = 587
    MAIL_PASSWORD: str = "opmtnxaglnnndifd"
    MAIL_FROM: str = "2563971049@qq.com"
    MAIL_STARTTLS: bool = True
    MAIL_SERVER: str = "smtp.qq.com"
    MAIL_SSL_TLS: bool = False
    MAIL_FROM_NAME: str = "AI-logo"



@lru_cache()
def get_settings() -> Settings:
    return Settings()

settings = get_settings()
