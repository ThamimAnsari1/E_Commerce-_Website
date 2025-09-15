from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import Length, EqualTo, DataRequired, Email, ValidationError
from market.model import User

class RegisterForm(FlaskForm):
    def validate_name(self, name_to_check):
        user = User.query.filter_by(name=name_to_check.data).first()
        if user:
            raise ValidationError("Username already exists. Try a different one.")

    def validate_email(self, email_to_check):
        user = User.query.filter_by(email_address=email_to_check.data).first()
        if user:
            raise ValidationError("Email already registered. Try a different one.")

    name = StringField("User Name", validators=[Length(min=5, max=30), DataRequired()])
    email = StringField("Email", validators=[Email(), DataRequired()])
    Password1 = PasswordField("Password", validators=[Length(min=8), DataRequired()])
    Password2 = PasswordField("Confirm Password", validators=[EqualTo("Password1"), DataRequired()])
    submit = SubmitField("Register")

class LoginForm(FlaskForm):
    name = StringField("User Name", validators=[DataRequired()])
    Password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Login")

class PurchaseForm(FlaskForm):
    submit = SubmitField("purchase")

class SellForm(FlaskForm):
    submit = SubmitField("sell")


