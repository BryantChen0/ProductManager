#File for the init the flask app
from flask import Flask
from app.extensions import db, login_manager
from config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)

    from app.route import main_routes
    app.register_blueprint(main_routes())

    with app.app_context():
        db.create_all()

    return app

