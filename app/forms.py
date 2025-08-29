from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, FloatField, IntegerField, TextAreaField, BooleanField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError
from app.models import User

class login_form(FlaskForm):
    username = StringField("Username", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')
    submit = SubmitField("Login")

class register_form(FlaskForm):
    username = StringField("Username", validators=[DataRequired(), Length(min=4, max = 64)])
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired(), Length(min=6)])
    check_password = PasswordField("Enter Password Again", validators=[DataRequired(),EqualTo("password")])
    submit = SubmitField("Register")

    def validate_username(self, username):
        user = User.query.filter_by(username = username.data).first()
        if user is not None:
            return ValidationError("Username exist")

    def validate_email(self, email):
        email = User.query.filter_by(email = email.data).first()
        if email is not None:
            return ValidationError("Email exist")

class product_form(FlaskForm):
    productname = StringField("Product name", validators=[DataRequired(), Length(max = 100)])
    price = FloatField("Price", validators=[DataRequired()])
    description = TextAreaField("Descrpition", validators=[Length(max = 1000)])
    stock = IntegerField("Stock", default=0, validators=[DataRequired()])
    submit = SubmitField("Save")