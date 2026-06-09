import jwt

from functools import wraps
from flask import request, jsonify, current_app


def token_required(f):

    @wraps(f)
    def decorated(*args, **kwargs):

        token = None
        auth_header = request.headers.get("Authorization")
       
        if auth_header:
            parts = auth_header.split(" ")
            if len(parts) == 2:
                token = parts[1]

        if not token:
            return jsonify({
                "message": "Token Missing"
            }), 401

        try:
            data = jwt.decode(
                token,
                current_app.config["SECRET_KEY"],
                algorithms=["HS256"]
            )
        except Exception:
            return jsonify({
                "message": "Invalid Token"
            }), 401

        return f(data, *args, **kwargs)

    return decorated


def admin_required(f):

    @wraps(f)
    def decorated(current_user, *args, **kwargs):

        if current_user["role"] != "admin":

            return jsonify({
                "message": "Admin Access Only"
            }), 403

        return f(current_user, *args, **kwargs)

    return decorated