import requests
from flask import Blueprint, Flask, jsonify, request
from flask_jwt_extended import create_access_token
from werkzeug.security import check_password_hash, generate_password_hash
from sqlalchemy.orm import Session
from sqlalchemy import select
from app import db 
from app.modules import User

bp = Blueprint("auth", __name__)
@bp.route("/register", methods={"POST"})
def register():

    # Getting the data
    things = request.get_json()
    name = things.get("name")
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

    with Session(bind=db.engine) as session:
        # checking if the emails has exist already
        check_email = session.scalars(select(Users).where(Users.email = email_input)).first()
        if check_email:
            return jsonify({
                "message": "Email is already exist",
                "status": 400
            }), 400
        
        # Add the new user to teh User tabble
        neww = User(name=name, email = email_input, password = password_hash)


