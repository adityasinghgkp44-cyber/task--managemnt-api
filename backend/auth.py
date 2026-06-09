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