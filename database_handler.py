import sqlalchemy
from sqlalchemy import (Column, Integer, String, DateTime)
from databases import Database

DATABASE_URL = "sqlite:///./app.db"

database = Database(DATABASE_URL)
metadata = sqlalchemy.MetaData()
engine = sqlalchemy.create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)
posts = sqlalchemy.Table(
    "posts",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("title", String, nullable=False),
    Column("content", String, nullable=False),
    Column("created_at", DateTime, nullable=False),
)
