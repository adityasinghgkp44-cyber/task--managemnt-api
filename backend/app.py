from flask_cors import CORS
from flask import Flask
from flask_pymongo import PyMongo
from flask_bcrypt import Bcrypt
from flask_cors import CORS
from config import Config
from extensions import mongo, bcrypt

app = Flask(__name__)
CORS(app)

app.config["MONGO_URI"] = Config.MONGO_URI
app.config["SECRET_KEY"] = Config.SECRET_KEY

mongo.init_app(app)
bcrypt.init_app(app)

CORS(app)

from routes.auth_routes import auth_bp
from routes.task_routes import task_bp

app.register_blueprint(auth_bp)
app.register_blueprint(task_bp)

if __name__ == "__main__":
    app.run(debug=True)
