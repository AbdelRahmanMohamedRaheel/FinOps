from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager

db = SQLAlchemy()       #Connects Flask to Postgresql
migrate = Migrate()                    #Tracks database structure changes zy adding or modifying
login_manager = LoginManager()              #Manages user authentication and keeps track of the currently logged-in user    