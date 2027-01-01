
import os
import qrcode

from flask import Blueprint, jsonify, request, session

from config.db_config import get_db

from models.qr_model import (
    add_qr,
    get_qr_by_item_id,
    update_qr
)


qr_bp = Blueprint('qr', __name__)


# FRONTEND URL
FRONTEND_URL = "http://127.0.0.1:5500/FrontEnd"


# QR IMAGE FOLDER
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

QR_FOLDER = os.path.abspath(
    os.path.join(BASE_DIR, '../FrontEnd/QR')
)

os.makedirs(QR_FOLDER, exist_ok=True)


# CREATE OR UPDATE QR CODE
def create_qr_for_item(item_id, item_type):

    qr_value = (
        FRONTEND_URL +
        "/ItemDetail.html?id=" +
        str(item_id) +
        "&type=" +
        item_type
    )

    qr_filename = "item_" + str(item_id) + ".png"

    qr_path = os.path.join(QR_FOLDER, qr_filename)

    existing_qr = get_qr_by_item_id(item_id)

    if existing_qr:
        update_qr(item_id, qr_value)
    else:
        add_qr(item_id, qr_value)

    # Generate QR Image
    qr = qrcode.make(qr_value)
    qr.save(qr_path)

    return qr_filename


# GENERATE QR CODE MANUALLY
@qr_bp.route('/api/qr/generate', methods=['POST'])
def generate_qr():

    user_id = session.get('user_id')

    if user_id is None:
        return jsonify({"message": "Please login first"}), 401

    data = request.get_json(silent=True)

    if not data or not data.get('item_id'):
        return jsonify({"message": "Item ID required"}), 400

    item_id = data.get('item_id')

    try:

        connection = get_db()
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT item_id, user_id, type
            FROM item
            WHERE item_id = %s
            """,
            (item_id,)
        )

        item = cursor.fetchone()

        cursor.close()
        connection.close()

        if item is None:
            return jsonify({"message": "Item not found"}), 404

        if item['user_id'] != user_id and session.get('role') != 'admin':
            return jsonify({"message": "Access denied"}), 403

        qr_filename = create_qr_for_item(item_id, item['type'])

        qr = get_qr_by_item_id(item_id)

        return jsonify({
            "message": "QR code generated successfully",
            "qr_id": qr['qr_id'],
            "item_id": item_id,
            "qr_value": qr['qr_value'],
            "qr_image": qr_filename
        }), 200

    except Exception as e:

        print("QR Generation Error:", e)

        return jsonify({
            "message": "Unable to generate QR code",
            "error": str(e)
        }), 500


# GET SINGLE QR CODE
@qr_bp.route('/api/qr/<int:item_id>', methods=['GET'])
def show_qr(item_id):

    user_id = session.get('user_id')

    if user_id is None:
        return jsonify({"message": "Please login first"}), 401

    try:

        connection = get_db()
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT user_id, type
            FROM item
            WHERE item_id = %s
            """,
            (item_id,)
        )

        item = cursor.fetchone()

        cursor.close()
        connection.close()

        if item is None:
            return jsonify({"message": "Item not found"}), 404

        if item['user_id'] != user_id and session.get('role') != 'admin':
            return jsonify({"message": "Access denied"}), 403

        qr_filename = create_qr_for_item(item_id, item['type'])

        qr = get_qr_by_item_id(item_id)

        return jsonify({
            "qr_id": qr['qr_id'],
            "item_id": qr['item_id'],
            "qr_value": qr['qr_value'],
            "generated_at": str(qr['generated_at']),
            "qr_image": qr_filename
        }), 200

    except Exception as e:

        print("Get QR Error:", e)

        return jsonify({
            "message": "Unable to fetch QR code",
            "error": str(e)
        }), 500


# GET ALL QR CODES OF LOGGED-IN STUDENT
@qr_bp.route('/api/qr/my', methods=['GET'])
def get_my_qr_codes():

    user_id = session.get('user_id')

    if user_id is None:
        return jsonify({"message": "Please login first"}), 401

    try:

        connection = get_db()
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                q.qr_id,
                q.item_id,
                q.qr_value,
                q.generated_at,
                i.name,
                i.type
            FROM qr_code q
            JOIN item i ON q.item_id = i.item_id
            WHERE i.user_id = %s
            ORDER BY q.generated_at DESC
        """

        cursor.execute(query, (user_id,))

        qr_codes = cursor.fetchall()

        cursor.close()
        connection.close()

        for qr in qr_codes:

            qr['qr_image'] = "item_" + str(qr['item_id']) + ".png"

            qr['generated_at'] = str(qr['generated_at'])

        return jsonify(qr_codes), 200

    except Exception as e:

        print("My QR Codes Error:", e)

        return jsonify({
            "message": "Unable to fetch QR codes",
            "error": str(e)
        }), 500


# GENERATE OR UPDATE QR CODES FOR ALL STUDENT ITEMS
@qr_bp.route('/api/qr/generate-missing', methods=['POST'])
def generate_missing_qr():

    user_id = session.get('user_id')

    if user_id is None:
        return jsonify({"message": "Please login first"}), 401

    try:

        connection = get_db()
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT item_id, type
            FROM item
            WHERE user_id = %s
            """,
            (user_id,)
        )

        items = cursor.fetchall()

        cursor.close()
        connection.close()

        for item in items:

            create_qr_for_item(
                item['item_id'],
                item['type']
            )

        return jsonify({
            "message": "All QR codes generated or updated successfully",
            "generated_count": len(items)
        }), 200

    except Exception as e:

        print("QR Update Error:", e)

        return jsonify({
            "message": "Unable to generate or update QR codes",
            "error": str(e)
        }), 500
