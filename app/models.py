from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import String, DateTime, Integer, ForeignKey
from datetime import datetime
from app import db

class User(db.Model):
    __tablename__ = "user_table"
    id : Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_name: Mapped[str] = mapped_column(String(255))
    email : Mapped[str] = mapped_column(String(255))
    password : Mapped[str] = mapped_column(String(255))
