from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

#implement databse and login manager instantiation through flask lib
db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = "main.login"