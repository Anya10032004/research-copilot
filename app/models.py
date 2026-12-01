from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import String, DateTime, Integer, ForeignKey
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from app import db


class User(db.Model):
    # __tablename__ = "user_table"
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    username =  db.Column(db.String(255))
    email =  db.Column(db.String(255))
    password = db.Column(db.String(255))
    papers = db.relationship("Paper", backref="owner", cascade="all, delete-orphan")
   

    def user_info(self):
        return {
            "id" : self.id,
            "username" : self.username,
            "email" : self.email,
        }


class Paper(db.Model):
    # __tablename__ = "paper_table"
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    original_title = db.Column(db.String(255))
    stored_title = db.Column(db.String(255))
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    
    def paper_info(self):
         return {
            "id" : self.id,
            "stored title" : self.stored_title,     
            "original title": self.original_title
             }




