from flask import Flask
from app.extensions import db, login_manager
from config import Config

#init the flask app class, add up database and loginmanager to app
#also add the blueprint made from the main_route to app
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

