from flask import Blueprint, request, jsonify
from bson import ObjectId

from app import mongo

from middleware.auth_middleware import (
    token_required,
    admin_required
)

task_bp = Blueprint("task", __name__)
@task_bp.route("/api/v1/tasks", methods=["POST"])
@token_required
def create_task(current_user):

    data = request.json

    title = data.get("title")
    description = data.get("description")

    if not title or not description:

        return jsonify({
            "message": "Title and Description required"
        }), 400

    task = {
        "title": title,
        "description": description,
        "created_by": current_user["email"]
    }

    mongo.db.tasks.insert_one(task)

    return jsonify({
        "message": "Task Created"
    }), 201
@task_bp.route("/api/v1/tasks", methods=["GET"])
@token_required
def get_tasks(current_user):

    tasks = []

    cursor = mongo.db.tasks.find(
        {
            "created_by": current_user["email"]
        }
    )

    for task in cursor:

        tasks.append({
            "id": str(task["_id"]),
            "title": task["title"],
            "description": task["description"],
            "created_by": task["created_by"]
        })

    return jsonify(tasks), 200
@task_bp.route("/api/v1/tasks/<task_id>", methods=["GET"])
@token_required
def get_task(current_user, task_id):

    task = mongo.db.tasks.find_one({
        "_id": ObjectId(task_id)
    })

    if not task:

        return jsonify({
            "message": "Task Not Found"
        }), 404

    return jsonify({
        "id": str(task["_id"]),
        "title": task["title"],
        "description": task["description"]
    })
@task_bp.route("/api/v1/tasks/<task_id>", methods=["PUT"])
@token_required
def update_task(current_user, task_id):

    data = request.json

    mongo.db.tasks.update_one(
        {
            "_id": ObjectId(task_id)
        },
        {
            "$set": {
                "title": data.get("title"),
                "description": data.get("description")
            }
        }
    )

    return jsonify({
        "message": "Task Updated"
    })
@task_bp.route("/api/v1/tasks/<task_id>", methods=["DELETE"])
@token_required
def delete_task(current_user, task_id):

    mongo.db.tasks.delete_one({
        "_id": ObjectId(task_id)
    })

    return jsonify({
        "message": "Task Deleted"
    })
@task_bp.route("/api/v1/admin/tasks", methods=["GET"])
@token_required
@admin_required
def admin_get_tasks(current_user):

    tasks = []

    cursor = mongo.db.tasks.find()

    for task in cursor:
        tasks.append({
            "id": str(task["_id"]),
            "title": task["title"],
            "description": task["description"]
        })

    return jsonify(tasks), 200