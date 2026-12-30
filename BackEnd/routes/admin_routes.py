
from flask import Blueprint, jsonify, session, request
from datetime import datetime

from models.admin_model import (
    get_admin_stats,
    get_total_users_report,
    get_lost_items_report,
    get_found_items_report,
    get_claims_report,
    get_matches_report,
    get_total_users_count,
    get_users_report,
    get_total_lost_items_count,
    get_total_found_items_count,
    get_total_claims_count,
    get_total_matched_items_count,
    get_lost_items_details_report,
    get_found_items_details_report,
    get_claims_details_report,
    get_matches_details_report
)

admin_bp = Blueprint('admin', __name__)


# ADMIN DASHBOARD STATISTICS
@admin_bp.route('/api/admin/stats', methods=['GET'])
def admin_stats():

    if session.get('role') != 'admin':
        return jsonify({
            "message": "Admin access required"
        }), 403

    try:
        stats = get_admin_stats()
        return jsonify(stats), 200

    except Exception as e:
        print("Admin Stats Error:", e)

        return jsonify({
            "message": "Unable to fetch admin statistics"
        }), 500


# DATE-WISE ADMIN REPORTS
@admin_bp.route('/api/admin/reports/<report_type>', methods=['GET'])
def admin_reports(report_type):

    if session.get('role') != 'admin':
        return jsonify({
            "message": "Admin access required"
        }), 403

    from_date = request.args.get('from_date')
    to_date = request.args.get('to_date')

    if not from_date or not to_date:
        return jsonify({
            "message": "Please select both dates"
        }), 400

    try:

        start_date = datetime.strptime(
            from_date, '%Y-%m-%d'
        ).date()

        end_date = datetime.strptime(
            to_date, '%Y-%m-%d'
        ).date()

        if start_date > end_date:
            return jsonify({
                "message": "From Date cannot be after To Date"
            }), 400

        # AVAILABLE REPORT FUNCTIONS
        reports = {
            'users': get_total_users_report,
            'lost': get_lost_items_report,
            'found': get_found_items_report,
            'claims': get_claims_report,
            'matches': get_matches_report
        }

        # CHECK REPORT TYPE
        if report_type not in reports:
            return jsonify({
                "message": "Invalid report type"
            }), 404

        # GENERATE SELECTED REPORT
        result = reports[report_type](
            start_date,
            end_date
        )

        return jsonify(result), 200

    except ValueError:
        return jsonify({
            "message": "Invalid date format"
        }), 400

    except Exception as e:
        print("Admin Report Error:", e)

        return jsonify({
            "message": "Unable to generate report"
        }), 500


# TOTAL USERS COUNT
@admin_bp.route('/api/admin/users-count', methods=['GET'])
def users_count():

    if session.get('role') != 'admin':
        return jsonify({
            "message": "Admin access required"
        }), 403

    try:
        result = get_total_users_count()
        return jsonify(result), 200

    except Exception as e:
        print("Users Count Error:", e)

        return jsonify({
            "message": "Unable to fetch users count"
        }), 500


# DATE-WISE USERS DETAILS REPORT
@admin_bp.route('/api/admin/users-report', methods=['GET'])
def users_report():

    if session.get('role') != 'admin':
        return jsonify({
            "message": "Admin access required"
        }), 403

    from_date = request.args.get('from_date')
    to_date = request.args.get('to_date')

    if not from_date or not to_date:
        return jsonify({
            "message": "Please select both dates"
        }), 400

    try:
        start_date = datetime.strptime(
            from_date, '%Y-%m-%d'
        ).date()

        end_date = datetime.strptime(
            to_date, '%Y-%m-%d'
        ).date()

        if start_date > end_date:
            return jsonify({
                "message": "From Date cannot be after To Date"
            }), 400

        users = get_users_report(start_date, end_date)

        return jsonify({
            "total_users": len(users),
            "users": users
        }), 200

    except ValueError:
        return jsonify({
            "message": "Invalid date format"
        }), 400

    except Exception as e:
        print("Users Report Error:", e)

        return jsonify({
            "message": "Unable to generate users report"
        }), 500


# GET LOST ITEMS COUNT
@admin_bp.route('/api/admin/lost-count', methods=['GET'])
def lost_count():

    if session.get('role') != 'admin':
        return jsonify({"message": "Admin access required"}), 403

    try:
        return jsonify(get_total_lost_items_count()), 200

    except Exception as e:
        print("Lost Count Error:", e)
        return jsonify({"message": "Unable to fetch lost items count"}), 500


# GET FOUND ITEMS COUNT
@admin_bp.route('/api/admin/found-count', methods=['GET'])
def found_count():

    if session.get('role') != 'admin':
        return jsonify({"message": "Admin access required"}), 403

    try:
        return jsonify(get_total_found_items_count()), 200

    except Exception as e:
        print("Found Count Error:", e)
        return jsonify({"message": "Unable to fetch found items count"}), 500


# GET CLAIMS COUNT
@admin_bp.route('/api/admin/claims-count', methods=['GET'])
def claims_count():

    if session.get('role') != 'admin':
        return jsonify({"message": "Admin access required"}), 403

    try:
        return jsonify(get_total_claims_count()), 200

    except Exception as e:
        print("Claims Count Error:", e)
        return jsonify({"message": "Unable to fetch claims count"}), 500


# GET MATCHED ITEMS COUNT
@admin_bp.route('/api/admin/matches-count', methods=['GET'])
def matches_count():

    if session.get('role') != 'admin':
        return jsonify({"message": "Admin access required"}), 403

    try:
        return jsonify(get_total_matched_items_count()), 200

    except Exception as e:
        print("Matches Count Error:", e)
        return jsonify({"message": "Unable to fetch matches count"}), 500


# COMMON FUNCTION TO VALIDATE REPORT DATES
def validate_report_dates():

    from_date = request.args.get('from_date')
    to_date = request.args.get('to_date')

    if not from_date or not to_date:
        return None, None, (jsonify({
            "message": "Please select both dates"
        }), 400)

    try:
        start_date = datetime.strptime(
            from_date, '%Y-%m-%d'
        ).date()

        end_date = datetime.strptime(
            to_date, '%Y-%m-%d'
        ).date()

        if start_date > end_date:
            return None, None, (jsonify({
                "message": "From Date cannot be after To Date"
            }), 400)

        return start_date, end_date, None

    except ValueError:
        return None, None, (jsonify({
            "message": "Invalid date format"
        }), 400)


# FORMAT REPORT DATES FOR JSON
def format_report_records(records):

    for record in records:
        for key, value in record.items():
            if hasattr(value, "strftime"):
                record[key] = value.strftime("%Y-%m-%d %H:%M:%S")

    return records


# LOST ITEMS DATE-WISE REPORT
@admin_bp.route('/api/admin/lost-report', methods=['GET'])
def lost_items_report_details():

    if session.get('role') != 'admin':
        return jsonify({"message": "Admin access required"}), 403

    start_date, end_date, error = validate_report_dates()

    if error:
        return error

    try:
        records = get_lost_items_details_report(start_date, end_date)
        records = format_report_records(records)

        return jsonify({
            "total_records": len(records),
            "items": records
        }), 200

    except Exception as e:
        print("Lost Report Error:", e)
        return jsonify({"message": "Unable to generate lost items report"}), 500


# FOUND ITEMS DATE-WISE REPORT
@admin_bp.route('/api/admin/found-report', methods=['GET'])
def found_items_report_details():

    if session.get('role') != 'admin':
        return jsonify({"message": "Admin access required"}), 403

    start_date, end_date, error = validate_report_dates()

    if error:
        return error

    try:
        records = get_found_items_details_report(start_date, end_date)
        records = format_report_records(records)

        return jsonify({
            "total_records": len(records),
            "items": records
        }), 200

    except Exception as e:
        print("Found Report Error:", e)
        return jsonify({"message": "Unable to generate found items report"}), 500


# CLAIMS DATE-WISE REPORT
@admin_bp.route('/api/admin/claims-report', methods=['GET'])
def claims_report_details():

    if session.get('role') != 'admin':
        return jsonify({"message": "Admin access required"}), 403

    start_date, end_date, error = validate_report_dates()

    if error:
        return error

    try:
        records = get_claims_details_report(start_date, end_date)
        records = format_report_records(records)

        return jsonify({
            "total_records": len(records),
            "claims": records
        }), 200

    except Exception as e:
        print("Claims Report Error:", e)
        return jsonify({"message": "Unable to generate claims report"}), 500


# MATCHES DATE-WISE REPORT
@admin_bp.route('/api/admin/matches-report', methods=['GET'])
def matches_report_details():

    if session.get('role') != 'admin':
        return jsonify({"message": "Admin access required"}), 403

    start_date, end_date, error = validate_report_dates()

    if error:
        return error

    try:
        records = get_matches_details_report(start_date, end_date)
        records = format_report_records(records)

        return jsonify({
            "total_records": len(records),
            "matches": records
        }), 200

    except Exception as e:
        print("Matches Report Error:", e)
        return jsonify({"message": "Unable to generate matches report"}), 500
