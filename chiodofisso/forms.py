from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length

class RegisterForm(FlaskForm):
    username = StringField('User Name:', validators=[DataRequired(), Length(min=2, max=30)])
    email_address = StringField('Email Address:', validators=[DataRequired(), Email()])
    password1 = PasswordField('Password:', validators=[DataRequired(), Length(min=8)])
    password2 = PasswordField('Confirm Password:', validators=[DataRequired(), EqualTo('password1')])
    submit = SubmitField('Create Account')