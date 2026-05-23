from functools import wraps

from flask import jsonify
from flask_jwt_extended import get_jwt_identity

from app.models.user import User


def roles_required(*roles):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            user_id = get_jwt_identity()
            user = User.query.get(user_id)

            if not user:
                return jsonify({"error": "Usuário não encontrado"}), 404

            if user.role not in roles:
                return jsonify({"error": "Permissão negada"}), 403

            return fn(*args, **kwargs)

        return wrapper

    return decorator
