from flask import Flask
from config import Config
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config.from_object(Config)
db = SQLAlchemy(app)

def shell_context():
    return {'db': db}
app.shell_context_processor(shell_context)

from app import routes
