from flask import Flask
from flask_sqlalchemy import SQLAlchemy

from flask_migrate import Migrate
from flask_bcrypt import Bcrypt
from flask_login import LoginManager
from flask_mail import Mail
from flask_wtf.csrf import CSRFProtect

app = Flask(__name__)

app.config['SECRET_KEY'] = 'e818e033fa8d53c16764a8ce8edb20e7'
# csrf = CSRFProtect(app)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///erp.db'


# Flask-Mail configuration
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USE_SSL'] = False  # SSL is disabled because TLS is enabled
app.config['MAIL_USERNAME'] = 'shewearecommerce@gmail.com'
app.config['MAIL_PASSWORD'] = 'hmkn hsdm ywir ykpo'
app.config['MAIL_DEFAULT_SENDER'] = 'SheWear@gmail.com'


db = SQLAlchemy(app)
mail = Mail(app) 

bcrypt = Bcrypt(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'
login_manager.login_message_category = 'info'

migrate = Migrate(app, db)




# DEBUGGING ROUTES (EMERGENCY)
# @app.before_request
# def list_routes():
#     for rule in app.url_map.iter_rules():
#         print(f"Route: {rule} | Methods: {list(rule.methods)}")


from app import routes
