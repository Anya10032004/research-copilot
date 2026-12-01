import requests
from flask import Blueprint, Flask, jsonify, request
from flask_jwt_extended import create_access_token
from werkzeug.security import check_password_hash, generate_password_hash
from sqlalchemy.orm import Session
from sqlalchemy import select
from app import db 
from app.models import User

auth_bp = Blueprint("auth", __name__)
@auth_bp.route("/register", methods=["POST"])
def register():

    # Getting the data
    things = request.get_json()
    name = things.get("username")
    email_input = things.get("email")
    password = things.get("password")
    password_hash = generate_password_hash(password)
    
    # checking missing values
    if not name or not email_input or not password:
        c = 0
        if not name:
            c += 1
        if not email_input:
            c += 1
        if not password:
            c += 1
        return jsonify({
            "message": f"{c} more data that is missing",
            "status": 400
        }), 400

    with Session(bind=db.engine) as session_yeah:
        # checking if the emails has exist already
        check_email = session_yeah.scalars(select(User).where(User.email == email_input)).first()
        if check_email:
            return jsonify({
                "message": "Email is already exist",
                "status": 400
            }), 400
        
        # Add the new user to teh User tabble
        neww = User(username=name, email = email_input, password = password_hash)
        session_yeah.add(neww)
        session_yeah.commit()
        return jsonify({"message": "User added successfully", "status": 201, "data": neww.user_info()}), 201



@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json() 
    email_input = data.get("email")
    password = data.get("password")

    if not email_input or not password:
        return jsonify({"message": "Missing required fields", "status": 400}), 400
    with Session(bind=db.engine) as session:
        # checking if the emails has exist already
        user = session.scalars(select(User).where(User.email == email_input)).first()
        if not user or not check_password_hash(user.password, password):
            return jsonify({
                "message": "Email or password is wrong",
                "status": 400
            }), 400
        
        token = create_access_token(
            identity=str(user.id),
            additional_claims={
                "id_user" : user.id,
                "username" : user.username,
                "email" : user.email
                }
        )
        
        return jsonify(
            {    "message": "Login successful", 
                "status": 200, 
                "data": user.user_info(),
                "access_token": token
            }
         ), 200