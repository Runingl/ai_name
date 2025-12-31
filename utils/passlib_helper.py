from passlib.context import CryptContext
from typing import Optional  

class PasslibHelper:
    
    _pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

    # 校验密码
    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        """
        校验明文密码与哈希密码是否匹配
        :param plain_password: 明文密码
        :param hashed_password: 已加密的哈希密码
        :return: 匹配返回True，不匹配返回False
        """
        if not (plain_password and hashed_password):
            return False
        return PasslibHelper._pwd_context.verify(plain_password, hashed_password)
    
    # 哈希密码加密
    @staticmethod
    def hash_password(plain_password: str) -> Optional[str]:
        """
        对明文密码进行bcrypt哈希加密
        :param plain_password: 明文密码
        :return: 加密后的哈希密码，明文为空返回None
        """
        if not plain_password:
            return None
        return PasslibHelper._pwd_context.hash(plain_password)
    

# if __name__ == '__main__':
#         print(PasslibHelper.hash_password("123456"))