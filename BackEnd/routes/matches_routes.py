
from flask import Blueprint, jsonify, session

from models.matches_model import (
    create_matches,
    get_all_matches,
    confirm_match,
    get_student_matches
)

matches_bp = Blueprint('matches', __name__)


# GET ALL MATCHES - ADMIN
@matches_bp.route('/api/admin/matches', methods=['GET'])
def show_matches():

    if session.get('role') != 'admin':
        return jsonify({
            "message": "Admin access required"
        }), 403

    try:

        create_matches()

        matches = get_all_matches()

        return jsonify(matches), 200

    except Exception as e:

        print("Matches Error:", e)

        return jsonify({
            "message": "Unable to fetch matches"
        }), 500


# CONFIRM MATCH
@matches_bp.route('/api/admin/confirm-match/<int:match_id>', methods=['PUT'])
def confirm_item_match(match_id):

    admin_id = session.get('user_id')

    if admin_id is None or session.get('role') != 'admin':
        return jsonify({
            "message": "Admin access required"
        }), 403

    try:

        result = confirm_match(match_id, admin_id)

        if result == 0:
            return jsonify({
                "message": "Match not found or already confirmed"
            }), 404

        return jsonify({
            "message": "Match confirmed successfully"
        }), 200

    except Exception as e:

        print("Confirm Match Error:", e)

        return jsonify({
            "message": "Unable to confirm match"
        }), 500


# GET MATCHES FOR STUDENT
@matches_bp.route('/api/student/matches', methods=['GET'])
def show_student_matches():

    if 'user_id' not in session:
        return jsonify({
            "message": "Please login first"
        }), 401

    if session.get('role') != 'student':
        return jsonify({
            "message": "Student access required"
        }), 403

    try:

        create_matches()

        user_id = session.get('user_id')

        matches = get_student_matches(user_id)

        return jsonify(matches), 200

    except Exception as e:

        print("Student Matches Error:", e)

        return jsonify({
            "message": "Unable to fetch student matches"
        }), 500
