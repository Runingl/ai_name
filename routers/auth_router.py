from fastapi import APIRouter,Query,Depends, HTTPException
from pydantic import EmailStr
from typing import Annotated
from dependencies import get_mail,get_session
from fastapi_mail import FastMail,MessageSchema,MessageType
from aiosmtplib import SMTPResponseException
from repository.user_pero import EmailCodeRepository,UserRepository
from schemas import ResponseOut
from db.database import AsyncSession
import random
import string

from schemas.user import RegisterIn, UserCreateSchema,LoginOut,LoginIn
from models.user import User
from utils.token_helper import AuthHandler

router = APIRouter(prefix="/auth",tags=["user"])

auth_handler = AuthHandler()



@router.get("/code",response_model=ResponseOut)
async def get_email_code(
    email:Annotated[EmailStr,Query(...)],
    mail:FastMail = Depends(get_mail),
    session: AsyncSession = Depends(get_session)
):
    """
    获取邮箱验证码接口
    :param email: 接收验证码的邮箱（自动校验格式合法性）
    :param mail: 邮件发送实例（依赖注入）
    :return: 发送成功提示
    """
    soure = string.digits*4
    code = "".join(random.sample(soure,4))
    message=MessageSchema(
        subject="【AI-logo】用户认证邮箱验证码",
        recipients=[email], 
        body=f"尊敬的用户，你的邮箱验证码为：{code}，该验证码5分钟内有效，请妥善保管并完成认证，切勿泄露给他人。",
        subtype=MessageType.plain, 
    )
    try:
         #解决qq邮箱非标准响应
         await mail.send_message(message)
         print("✅ 邮件发送逻辑执行完成（未触发异常）")
    except SMTPResponseException as e:
        if e.code == -1 and b"\\x00\\x00\\x00" in str(e).encode():
            print("忽略qq邮箱SMTP 关闭阶段的非标准响应（邮件已成功发送）！")

            email_code_repo = EmailCodeRepository(session=session)
            await email_code_repo.create(email,code)
        else:
            raise HTTPException(status_code=500,detail="邮件发送失败")
    return ResponseOut()


@router.post("/register",response_model=ResponseOut)
async def register(
    data: RegisterIn,
    session: AsyncSession = Depends(get_session),
):
    user_repo = UserRepository(session=session)
    email_exist = await user_repo.email_is_exist(email=str(data.email))
    if email_exist:
        raise HTTPException(status_code=400,detail="该邮箱已存在！")
    
    email_code_repo = EmailCodeRepository(session=session)
    email_code_math = await email_code_repo.check_email_code(email=str(data.email), code=str(data.code))
    if not email_code_math:
        raise HTTPException(status_code=400, detail="邮箱验证码错误！")
    try:
        await user_repo.create(UserCreateSchema(email=str(data.email),password=data.password,username=data.username))
    except Exception as e:
        raise HTTPException(status_code=500,detail=str(e))
    return ResponseOut()


@router.post("/login",response_model=LoginOut)
async def login(
    data: LoginIn,
    session:AsyncSession = Depends(get_session)
):
    user_repo = UserRepository(session=session)
    user: User | None =await user_repo.get_by_email(str(data.email))
    if not user:
        raise HTTPException(status_code=400,detail="该用户不存在！")
    if not user.verify_password(data.password):
        raise HTTPException(status_code=400,detail="邮箱或密码错误!")
    
    token = auth_handler.encode_login_token(user.id)
    return {
        "user":user,
        "token":token['access_token']
    }