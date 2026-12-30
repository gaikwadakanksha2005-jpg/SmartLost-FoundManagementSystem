
from flask import Blueprint, jsonify, session

from models.item_status_model import get_item_status_history

item_status_bp = Blueprint('item_status', __name__)


# GET ITEM STATUS HISTORY
@item_status_bp.route('/api/item-status-history/<int:item_id>', methods=['GET'])
def show_item_status_history(item_id):

    if 'user_id' not in session:
        return jsonify({
            "message": "Please login first"
        }), 401

    try:

        history = get_item_status_history(item_id)

        return jsonify(history), 200

    except Exception as e:

        print("Item Status History Error:", e)

        return jsonify({
            "message": "Unable to fetch item status history"
        }), 500
