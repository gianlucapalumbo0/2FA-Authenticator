from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError
from chiodofisso.models import User


class RegisterForm(FlaskForm):

    def validate_username(self, username_to_check):
        user = User.query.filter_by(username=username_to_check.data).first()
        if user:
            raise ValidationError('Username già in uso! Scegline un altro.')
        
    def validate_email_address(self, email_address_to_check):
        email_address = User.query.filter_by(email_address=email_address_to_check.data).first()
        if email_address:
            raise ValidationError('Indirizzo email già in uso! Scegline un altro.')
    
    username = StringField('User Name:', validators=[DataRequired(), Length(min=2, max=30)])
    email_address = StringField('Email Address:', validators=[DataRequired(), Email()])
    password1 = PasswordField('Password:', validators=[DataRequired(), Length(min=8)])
    password2 = PasswordField('Confirm Password:', validators=[DataRequired(), EqualTo('password1')])
    submit = SubmitField('Create Account')



class LoginForm(FlaskForm):
    username = StringField('User Name:', validators=[DataRequired()])
    password = PasswordField('Password:', validators=[DataRequired()])
    token = StringField('Token', validators=[DataRequired(), Length(6, 6)])
    submit = SubmitField('Sign In')


class PurchaseProductForm(FlaskForm):
    submit = SubmitField('Acquista!')



    


