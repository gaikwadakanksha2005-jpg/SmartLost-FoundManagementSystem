
from flask import Blueprint, jsonify, request, session

from models.user_model import check_user, register_user, login_user

auth_bp = Blueprint('auth', __name__)


# STUDENT REGISTRATION
@auth_bp.route('/api/register', methods=['POST'])
def registration():

    data = request.get_json()
    if not data:
        return jsonify({"message": "Invalid data"})

    user = check_user(data['email'])

    if user:
        return jsonify({
            "message": "Student already exists"
        })

    register_user(data)

    return jsonify({
        "message": "Student registered successfully"
    })


# LOGIN
@auth_bp.route('/api/login', methods=['POST'])
def login():

    data = request.get_json()
    if not data:
        return jsonify({"message": "Invalid data"})

    user = login_user(
        data['email'],
        data['password']
    )

    if user:

        if user['role'].lower() != data['role'].lower():
            return jsonify({
                "message": "Please select correct Login As"
            })

        # Create Session
        session['user_id'] = user['user_id']
        session['name'] = user['name']
        session['role'] = user['role']

        return jsonify({
            "message": "Login successful",
            "user": user
        })

    else:
        return jsonify({
            "message": "Invalid email or password"
        })


# LOGOUT
@auth_bp.route('/api/logout', methods=['POST'])
def logout():

    session.clear()

    return jsonify({
        "message": "Logout successful"
    })
