
from flask import Blueprint, jsonify, session

from models.notification_model import (
    get_notifications,
    mark_notification_read
)

notification_bp = Blueprint('notification', __name__)


# GET USER NOTIFICATIONS
@notification_bp.route('/api/notifications', methods=['GET'])
def view_notifications():

    if 'user_id' not in session:
        return jsonify({"message": "Please login first"}), 401

    user_id = session['user_id']

    notifications = get_notifications(user_id)

    return jsonify(notifications), 200


# MARK NOTIFICATION AS READ
@notification_bp.route(
    '/api/notifications/read/<int:notification_id>',
    methods=['PUT']
)
def read_notification(notification_id):

    if 'user_id' not in session:
        return jsonify({"message": "Please login first"}), 401

    user_id = session['user_id']

    result = mark_notification_read(notification_id, user_id)

    if result == 1:
        return jsonify({
            "message": "Notification marked as read"
        }), 200

    return jsonify({
        "message": "Notification not found"
    }), 404

