
from flask import Blueprint, jsonify, request, session

from models.claim_model import (
    add_claim,
    get_claim_secret_question,
    get_my_claims,
    get_all_claims,
    get_approved_claims,
    get_all_claim_history,
    approve_claim,
    complete_handover,
    reject_claim,
    get_claim_user_id
)

from models.notification_model import add_notification, get_admin_ids

claim_bp = Blueprint('claim', __name__)


# GET SECRET QUESTION
@claim_bp.route('/api/claim/secret-question/<int:item_id>', methods=['GET'])
def claim_secret_question(item_id):

    if session.get('user_id') is None:
        return jsonify({"message": "Please login first"}), 401

    try:

        result = get_claim_secret_question(item_id)

        if result is None or not result['secret_question']:
            return jsonify({
                "message": "No confirmed match or secret question found."
            }), 404

        return jsonify({
            "secret_question": result['secret_question']
        }), 200

    except Exception as e:

        print("Secret Question Error:", e)

        return jsonify({
            "message": "Unable to fetch secret question"
        }), 500


# SUBMIT CLAIM
@claim_bp.route('/api/claim', methods=['POST'])
def submit_claim():

    user_id = session.get('user_id')

    if user_id is None:
        return jsonify({"message": "Please login first"}), 401

    data = request.get_json()

    if not data:
        return jsonify({"message": "Invalid request"}), 400

    item_id = data.get('item_id')
    description = data.get('claim_description', '').strip()
    secret_answer = data.get('secret_answer', '').strip()

    if not item_id or not description or not secret_answer:
        return jsonify({
            "message": "Please enter all required details"
        }), 400

    try:

        item_id = int(item_id)

        if item_id <= 0:
            return jsonify({"message": "Invalid item ID"}), 400

        result = add_claim(
            user_id,
            item_id,
            description,
            secret_answer
        )

        if result['status'] == 'not_found':
            return jsonify({
                "message": "Found item not found"
            }), 404

        if result['status'] == 'own_item':
            return jsonify({
                "message": "You cannot claim your own found item"
            }), 403

        if result['status'] == 'already_returned':
            return jsonify({
                "message": "This item has already been returned"
            }), 400

        if result['status'] == 'no_match':
            return jsonify({
                "message": "No confirmed match found for this item."
            }), 400

        if result['status'] == 'wrong_answer':
            return jsonify({
                "message": "Incorrect secret answer. Please try again."
            }), 400

        admins = get_admin_ids()

        for admin in admins:
            add_notification(
                admin[0],
                user_id,
                "New claim submitted. Please check pending claims."
            )

        return jsonify({
            "message": "Claim submitted successfully",
            "claim_id": result['claim_id'],
            "claim_status": "pending"
        }), 200

    except ValueError:
        return jsonify({
            "message": "Invalid item ID"
        }), 400

    except Exception as e:

        print("Claim Error:", e)

        return jsonify({
            "message": "Unable to submit claim",
            "error": str(e)
        }), 500


# GET MY CLAIMS
@claim_bp.route('/api/my-claims', methods=['GET'])
def show_my_claims():

    user_id = session.get('user_id')

    if user_id is None:
        return jsonify({"message": "Please login first"}), 401

    try:

        claims = get_my_claims(user_id)

        return jsonify(claims), 200

    except Exception as e:

        print("My Claims Error:", e)

        return jsonify({
            "message": "Unable to fetch claims"
        }), 500


# GET ALL PENDING CLAIMS FOR ADMIN
@claim_bp.route('/api/admin/pending-claims', methods=['GET'])
def get_pending_claims():

    if session.get('role') != 'admin':
        return jsonify({
            "message": "Admin access required"
        }), 403

    try:

        claims = get_all_claims()

        return jsonify(claims), 200

    except Exception as e:

        print("Pending Claims Error:", e)

        return jsonify({
            "message": "Unable to fetch pending claims"
        }), 500


# GET ALL APPROVED CLAIMS FOR ADMIN
@claim_bp.route('/api/admin/approved-claims', methods=['GET'])
def get_approved_claims_route():

    if session.get('role') != 'admin':
        return jsonify({
            "message": "Admin access required"
        }), 403

    try:

        claims = get_approved_claims()

        return jsonify(claims), 200

    except Exception as e:

        print("Approved Claims Error:", e)

        return jsonify({
            "message": "Unable to fetch approved claims"
        }), 500


# GET COMPLETE CLAIM HISTORY FOR ADMIN
@claim_bp.route('/api/admin/claim-history', methods=['GET'])
def admin_claim_history():

    if session.get('role') != 'admin':
        return jsonify({
            "message": "Admin access required"
        }), 403

    try:

        claims = get_all_claim_history()

        return jsonify(claims), 200

    except Exception as e:

        print("Claim History Error:", e)

        return jsonify({
            "message": "Unable to fetch claim history"
        }), 500


# APPROVE CLAIM
@claim_bp.route('/api/admin/approve-claim/<int:claim_id>', methods=['PUT'])
def admin_approve_claim(claim_id):

    admin_id = session.get('user_id')

    if admin_id is None or session.get('role') != 'admin':
        return jsonify({
            "message": "Admin access required"
        }), 403

    try:

        student_id = get_claim_user_id(claim_id)

        if student_id is None:
            return jsonify({
                "message": "Claim not found or already processed"
            }), 404

        result = approve_claim(claim_id, admin_id)

        if result == 0:
            return jsonify({
                "message": "Claim not found or already processed"
            }), 404

        add_notification(
            student_id,
            admin_id,
            "Your claim has been approved. Please wait for the admin to complete the item handover."
        )

        return jsonify({
            "message": "Claim approved. Handover is pending."
        }), 200

    except Exception as e:

        print("Approve Claim Error:", e)

        return jsonify({
            "message": "Unable to approve claim"
        }), 500


# COMPLETE HANDOVER
@claim_bp.route('/api/admin/complete-handover/<int:claim_id>', methods=['PUT'])
def admin_complete_handover(claim_id):

    admin_id = session.get('user_id')

    if admin_id is None or session.get('role') != 'admin':
        return jsonify({
            "message": "Admin access required"
        }), 403

    try:

        result = complete_handover(claim_id, admin_id)

        if result == 0:
            return jsonify({
                "message": "Approved claim not found or handover already completed"
            }), 404

        student_id = get_claim_user_id(claim_id)

        if student_id is not None:
            add_notification(
                student_id,
                admin_id,
                "Your item handover has been completed. Your item is now marked as Returned."
            )

        return jsonify({
            "message": "Item handover completed successfully"
        }), 200

    except Exception as e:

        print("Complete Handover Error:", e)

        return jsonify({
            "message": "Unable to complete handover"
        }), 500


# REJECT CLAIM
@claim_bp.route('/api/admin/reject-claim/<int:claim_id>', methods=['PUT'])
def admin_reject_claim(claim_id):

    admin_id = session.get('user_id')

    if admin_id is None or session.get('role') != 'admin':
        return jsonify({
            "message": "Admin access required"
        }), 403

    try:

        student_id = get_claim_user_id(claim_id)

        if student_id is None:
            return jsonify({
                "message": "Claim not found or already processed"
            }), 404

        result = reject_claim(claim_id, admin_id)

        if result == 0:
            return jsonify({
                "message": "Claim not found or already processed"
            }), 404

        add_notification(
            student_id,
            admin_id,
            "Your claim has been rejected. Please contact the admin for details."
        )

        return jsonify({
            "message": "Claim rejected successfully"
        }), 200

    except Exception as e:

        print("Reject Claim Error:", e)

        return jsonify({
            "message": "Unable to reject claim"
        }), 500
