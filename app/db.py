import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlmodel import SQLModel


load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL, pool_pre_ping=True)


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)
