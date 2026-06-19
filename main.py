from fastapi import FastAPI, Depends, HTTPException
from database import create_db_and_table, engine
from model import UserCreate, User, UserView
from utils import get_password_hash, create_token, password_hash, get_current_user
from sqlmodel import Session, select
from fastapi.security import OAuth2PasswordRequestForm
from typing import Annotated, List
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
  create_db_and_table
  yield


app = FastAPI(lifespan= lifespan)



#register
@app.post("/register", response_model = UserView)
def register_user(user:UserCreate):
  
  new_user = User(
    username = user.username,
    email = user.email,
    hashed_password = get_password_hash(user.password)
  )

  with Session(engine) as session:
    session.add(new_user)
    session.commit()
    session.refresh(new_user)
    return new_user
  
@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends() ):
  print("Login endpoint called")
  with Session(engine) as session:
    user = session.exec(select(User).where(User.username == form_data.username)).first()

    if not user:
      raise HTTPException(status_code= 404, detail="User Not found")
    
    if not password_hash.verify(form_data.password, user.hashed_password):
      raise HTTPException(status_code= 401, detail = "Wrong Password")
    
    access_token = create_token(form_data.username)

    return {"access_token":access_token, "token_type":"bearer"}
  
@app.get("/user/me", response_model = UserView)
def get_me(current_user: Annotated[User, Depends(get_current_user)]):
  return current_user


@app.get("/user",response_model = list[UserView], dependencies= [Depends(get_current_user)])
def get_all_users():
  with Session(engine) as session:
    users = session.exec(select(User)).all()
    return users
  


if __name__ == "__main__":
  pass
 
  