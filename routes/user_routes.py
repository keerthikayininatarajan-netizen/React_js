from flask import Blueprint, jsonify

user_bp = Blueprint('user_bp', __name__)

@user_bp.route('/users')
def users():

    data = [
        {
            "id": 1,
            "name": "John"
        },
        {
            "id": 2,
            "name": "Alice"
        }
    ]

    return jsonify(data)