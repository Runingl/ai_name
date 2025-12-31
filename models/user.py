from db.database import Base
from sqlalchemy import Integer, String, DateTime
from sqlalchemy.orm import Mapped, mapped_column  
from utils.passlib_helper import PasslibHelper
from datetime import datetime  

class User(Base):
    __tablename__ = 'user'


    id: Mapped[int] = mapped_column(Integer, primary_key=True)  #
    email: Mapped[str] = mapped_column(String(100), unique=True)
    username: Mapped[str] = mapped_column(String(100))
    _password: Mapped[str] = mapped_column(String(200) )

    @property
    def password(self) -> str:
        raise AttributeError("密码哈希值不允许直接访问！")

    @password.setter
    def password(self, plain_password: str) -> None:
        if not plain_password:
            raise ValueError("明文密码不能为空！")
        self._password = PasslibHelper.hash_password(plain_password)

    def verify_password(self, plain_password: str) -> bool:
        return PasslibHelper.verify_password(plain_password, self._password)


class EmailCode(Base):
    __tablename__ = 'email_code'

    id: Mapped[int] = mapped_column(Integer, primary_key=True,autoincrement=True)
    email: Mapped[str] = mapped_column(String(100))
    code: Mapped[str] = mapped_column(String(10)) 
    create_time: Mapped[datetime] = mapped_column(DateTime,default=datetime.now)  