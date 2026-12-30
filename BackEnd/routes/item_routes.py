
import os

from flask import Blueprint, jsonify, request, session
from werkzeug.utils import secure_filename

from models.item_model import (
    add_item,
    get_lost_items,
    get_found_items,
    get_all_items,
    get_student_dashboard_items
)

from models.notification_model import add_notification, get_admin_ids

from routes.qr_routes import create_qr_for_item


item_bp = Blueprint('item', __name__)


# IMAGE FOLDER PATH
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LOST_FOLDER = os.path.abspath(
    os.path.join(BASE_DIR, '../FrontEnd/Images/Lost')
)

FOUND_FOLDER = os.path.abspath(
    os.path.join(BASE_DIR, '../FrontEnd/Images/Found')
)

os.makedirs(LOST_FOLDER, exist_ok=True)
os.makedirs(FOUND_FOLDER, exist_ok=True)


# REPORT LOST ITEM

# REPORT LOST ITEM
@item_bp.route('/api/item', methods=['POST'])
def report_item():

    user_id = session.get('user_id')

    if user_id is None:
        return jsonify({"message": "Please login first"}), 401

    data = request.form.to_dict()
    photo = request.files.get('photo')

    data['user_id'] = user_id
    data['type'] = "lost"

    # SECRET QUESTION AND ANSWER
    data['secret_question'] = request.form.get('secret_question')
    data['secret_answer'] = request.form.get('secret_answer')

    try:

        if photo and photo.filename:
            image_name = secure_filename(photo.filename)
            photo.save(os.path.join(LOST_FOLDER, image_name))
            data['image'] = image_name
        else:
            data['image'] = ''

        item_id = add_item(data)

        # GENERATE QR CODE
        qr_image = create_qr_for_item(item_id, "lost")

        # SEND NOTIFICATION TO ADMIN
        admins = get_admin_ids()

        for admin in admins:
            add_notification(
                admin[0],
                user_id,
                "A student has reported a new Lost Item. Please check the reports."
            )

        return jsonify({
            "message": "Item reported successfully",
            "item_id": item_id,
            "qr_image": qr_image
        }), 200

    except Exception as e:

        print("Lost Item Error:", e)

        return jsonify({
            "message": "Unable to report item",
            "error": str(e)
        }), 500

# GET LOST ITEMS
@item_bp.route('/api/item', methods=['GET'])
def show_lost_items():

    try:

        items = get_lost_items()

        return jsonify(items), 200

    except Exception as e:

        print("Get Lost Items Error:", e)

        return jsonify({
            "message": "Unable to fetch lost items"
        }), 500


# REPORT FOUND ITEM
@item_bp.route('/api/found-item', methods=['POST'])
def report_found_item():

    user_id = session.get('user_id')

    if user_id is None:
        return jsonify({"message": "Please login first"}), 401

    data = request.form.to_dict()
    photo = request.files.get('photo')

    data['user_id'] = user_id
    data['type'] = "found"

    try:

        if photo and photo.filename:
            image_name = secure_filename(photo.filename)
            photo.save(os.path.join(FOUND_FOLDER, image_name))
            data['image'] = image_name
        else:
            data['image'] = ''

        item_id = add_item(data)

        # GENERATE QR CODE
        qr_image = create_qr_for_item(item_id, "found")

        # SEND NOTIFICATION TO ADMIN
        admins = get_admin_ids()

        for admin in admins:
            add_notification(
                admin[0],
                user_id,
                "A student has reported a new Found Item. Please check the reports."
            )

        return jsonify({
            "message": "Found item reported successfully",
            "item_id": item_id,
            "qr_image": qr_image
        }), 200

    except Exception as e:

        print("Found Item Error:", e)

        return jsonify({
            "message": "Unable to report item",
            "error": str(e)
        }), 500


# GET FOUND ITEMS
@item_bp.route('/api/found-items', methods=['GET'])
def show_found_items():

    try:

        items = get_found_items()

        return jsonify(items), 200

    except Exception as e:

        print("Get Found Items Error:", e)

        return jsonify({
            "message": "Unable to fetch found items"
        }), 500


# GET ALL ITEMS FOR ADMIN
@item_bp.route('/api/admin/all-items', methods=['GET'])
def show_all_items():

    if session.get('role') != 'admin':
        return jsonify({"message": "Admin access required"}), 403

    try:

        items = get_all_items()

        return jsonify(items), 200

    except Exception as e:

        print("Get All Items Error:", e)

        return jsonify({
            "message": "Unable to fetch all items"
        }), 500


# GET LOGGED-IN STUDENT DASHBOARD ITEMS
@item_bp.route('/api/student/dashboard-items', methods=['GET'])
def student_dashboard_items():

    user_id = session.get('user_id')

    if user_id is None:
        return jsonify({"message": "Please login first"}), 401

    try:

        data = get_student_dashboard_items(user_id)

        return jsonify(data), 200

    except Exception as e:

        print("Student Dashboard Error:", e)

        return jsonify({
            "message": "Unable to fetch dashboard items"
        }), 500
