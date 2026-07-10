from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from utils.roles import roles_required

from services.profile_service import get_profile

profile_bp = Blueprint("profile", __name__)


@profile_bp.route("/profile", methods=["GET"])
@roles_required("admin")
def profile():

    user_id = int(get_jwt_identity())
    result = get_profile(user_id)
    
    if not result["success"]:
        return jsonify(result), 404

    return jsonify(result), 200
