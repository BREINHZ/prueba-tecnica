from passlib.context import CryptContext
from datetime import datetime, timedelta
from jose import jwt
from app.core.config import settings

from passlib.context import CryptContext
pwd = CryptContext(schemes=["bcrypt"])
pwd.hash("admin123")

pwd_context = CryptContext(schemes=["bcrypt"])

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(password, hashed):
    return pwd_context.verify(password, hashed)

def create_access_token(data: dict):
    expire = datetime() + timedelta(minutes=settings.JWT_EXPIRE_MINUTES)
    data.update({"exp": expire})
    return jwt.encode(data, settings.JWT_SECRET_KEY, algorithm="HS256")


from passlib.context import CryptContext
pwd = CryptContext(schemes=["bcrypt"])
pwd.hash("admin123")
