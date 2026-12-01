from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_migrate import Migrate

db = SQLAlchemy() # Intiliaze database
jwt = JWTManager() # Intiliaze jwt 
migrate = Migrate()