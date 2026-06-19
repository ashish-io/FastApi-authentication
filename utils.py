from pwdlib import PasswordHash
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
import jwt
from datetime import datetime, timedelta
from typing import Annotated
from sqlmodel import Session, select
from database import engine
from model import User
from dotenv import load_dotenv
import os

load_dotenv()


token_extractor = OAuth2PasswordBearer(tokenUrl = "login")

SECRET_KEY = os.getenv("Secret_key") 
ALGORITHM = "HS256"

password_hash = PasswordHash.recommended()

def get_password_hash(plain_password: str):
  return password_hash.hash(plain_password)

def create_token(username: str):
  payload = {
    "sub": username,
    "exp": datetime.utcnow() + timedelta(minutes=30)
  }

  token = jwt.encode(payload, SECRET_KEY, algorithm= ALGORITHM)
  return token


def get_current_user(token: Annotated[str, Depends(token_extractor)]):

  payload = jwt.decode(token, SECRET_KEY, algorithms= ALGORITHM)
  username = payload.get("sub")
  
  if username is None:
    raise HTTPException(status_code = 401, detail="Invalid token")
  
  with Session(engine) as session:
    user = session.exec(select(User).where(User.username == username)).first()

    if not user:
      raise HTTPException(status_code= 401, detail = "User not found")
    
  return user





  