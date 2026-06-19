from sqlmodel import create_engine, SQLModel
from model import User

database_name = "userdatabase.db"
database_url = f"sqlite:///{database_name}"
engine = create_engine(database_url)

def create_db_and_table():
  SQLModel.metadata.create_all(engine)
