import os

from flask import Blueprint, jsonify, request, session
from werkzeug.utils import secure_filename

from models.item_model import add_item, get_lost_items , get_found_items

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
@item_bp.route('/api/item', methods=['POST'])
def report_item():

    user_id = session.get('user_id')

    if user_id is None:
        return jsonify({"message": "Please login first"}), 401

    data = request.form.to_dict()
    photo = request.files.get('photo')

    data['user_id'] = user_id
    data['type'] = "lost"

    try:

        if photo and photo.filename:
            image_name = secure_filename(photo.filename)
            photo.save(os.path.join(LOST_FOLDER, image_name))
            data['image'] = image_name
        else:
            data['image'] = ''

        item_id = add_item(data)

        return jsonify({
            "message": "Item reported successfully",
            "item_id": item_id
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

