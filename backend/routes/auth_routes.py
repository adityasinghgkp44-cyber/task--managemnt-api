from flask import Blueprint, request, jsonify
from extensions import mongo, bcrypt

import jwt
import datetime

from flask import current_app

from utils.validators import validate_user

auth_bp = Blueprint("auth", __name__)
from flask import Blueprint, request, jsonify
from app import mongo, bcrypt

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/api/v1/auth/register", methods=["POST"])
def register():

    data = request.json

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    existing = mongo.db.users.find_one({"email": email})

    if existing:
        return jsonify({"message":"Email already exists"}),400

    hashed_password = bcrypt.generate_password_hash(password).decode("utf-8")

    mongo.db.users.insert_one({
        "name": name,
        "email": email,
        "password": hashed_password,
        "role": "user"
    })

    return jsonify({"message":"User registered"}),201
@auth_bp.route("/api/v1/auth/login", methods=["POST"])
def login():

    data = request.json

    email = data.get("email")
    password = data.get("password")

    user = mongo.db.users.find_one({"email": email})

    if not user:
        return jsonify({"message":"Invalid Credentials"}),401

    if not bcrypt.check_password_hash(user["password"], password):
        return jsonify({"message":"Invalid Credentials"}),401

    token = jwt.encode(
        {
            "email": email,
            "role": user["role"],
            "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=24)
        },
        current_app.config["SECRET_KEY"],
        algorithm="HS256"
    )

    return jsonify({"token": token}),200