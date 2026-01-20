from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///chiodofisso.db'
app.config['SECRET_KEY'] = 'f9c4d2a1e8b7c6d5f0a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3'

db = SQLAlchemy(app)

from chiodofisso import routes