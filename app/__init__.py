from flask import Flask,jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_migrate import Migrate

db = SQLAlchemy() #create db
jwt=JWTManager()  #create jwt manger
migrate=Migrate()# for database

#---------------------
@jwt.unauthorized_loader
def unauthorized_callback(reason):
    return jsonify(error="Missing or invalid JWT", reason=reason), 401

@jwt.invalid_token_loader
def invalid_token_callback(reason):
    return jsonify(error="Invalid JWT", reason=reason), 422

@jwt.expired_token_loader
def expired_token_callback(jwt_header, jwt_payload):
    return jsonify(error="Token expired"), 401

#--------------------------

def create_app():
    app = Flask(__name__)
    app.config.from_object('app.config.Config')

    db.init_app(app)  #initilze app
    jwt.init_app(app) #initilize jwt
    migrate.init_app(app, db) #connection 
    
    # Import models here to avoid circular import
    from app.models.user import User
    from app.models.category import Category
    from app.models.task import Task
    
    from app.routes.auth import auth_bp
    from app.routes.tasks import tasks_bp
    from app.routes.categories import categories_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(tasks_bp)
    app.register_blueprint(categories_bp)

    return app
