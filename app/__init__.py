from flask import Flask
from flask_jwt_extended import JWTManager 
from flask_sqlalchemy import SQLAlchemy
from app.config import Config
from app.errors import register_error_handlers
from app.extensions import db, jwt, migrate
import os
UPLOAD_FOLDER = os.path.join(os.getcwd(), "uploads")

def create_app(config_class = Config): # create_app() function is used to changes on flask application
    app_cop =  Flask(__name__) # Making the Flask app 
    app_cop.config.from_object(config_class) #After initialize the flask app above, we set up configuration
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    db.init_app(app_cop) # Initialize database
    jwt.init_app(app_cop) # Initilaize jwt
    migrate.init_app(app_cop, db) # Initilaize migration

    from app.routes.auth import auth_bp
    from app.routes.papers import paper_bp

    app_cop.register_blueprint(auth_bp, url_prefix="/api")
    app_cop.register_blueprint(paper_bp, url_prefix="/api")


    return app_cop