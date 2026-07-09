from flask import Blueprint, request, jsonify
from services.auth_service import login

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/login", methods=["POST"])
def login_api():

    data = request.get_json()

    email = data.get("email")
    password = data.get("password")

    result = login(email, password)

    if not result["success"]:
        return jsonify(result), 401

    return jsonify(result), 200
