
from config.db_config import get_db


# GET ADMIN DASHBOARD COUNTS
def get_admin_stats():

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    # TOTAL REPORTS
    cursor.execute("""
        SELECT COUNT(*) AS total_reports
        FROM item
    """)
    total = cursor.fetchone()

    # PENDING CLAIMS
    cursor.execute("""
        SELECT COUNT(*) AS pending_claims
        FROM claim
        WHERE claim_status = 'pending'
    """)
    pending = cursor.fetchone()

    # APPROVED CLAIMS
    cursor.execute("""
        SELECT COUNT(*) AS matched
        FROM claim
        WHERE claim_status = 'approved'
    """)
    matched = cursor.fetchone()

    # RETURNED ITEMS
    cursor.execute("""
        SELECT COUNT(*) AS returned
        FROM item
        WHERE status = 'Returned'
    """)
    returned = cursor.fetchone()

    cursor.close()
    connection.close()

    return {
        "total_reports": total["total_reports"],
        "pending_claims": pending["pending_claims"],
        "matched": matched["matched"],
        "returned": returned["returned"]
    }


# COMMON FUNCTION FOR REPORT COUNT
def get_report_count(query, params):

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(query, params)
        result = cursor.fetchone()
        return result

    finally:
        cursor.close()
        connection.close()


# 1. TOTAL USERS REPORT
def get_total_users_report(from_date, to_date):

    query = """
        SELECT COUNT(*) AS total_users
        FROM `user`
        WHERE DATE(created_at) BETWEEN %s AND %s
    """

    return get_report_count(query, (from_date, to_date))


# 2. LOST ITEMS REPORT
def get_lost_items_report(from_date, to_date):

    query = """
        SELECT COUNT(*) AS total_lost_items
        FROM item
        WHERE type = 'lost'
        AND date BETWEEN %s AND %s
    """

    return get_report_count(query, (from_date, to_date))


# 3. FOUND ITEMS REPORT
def get_found_items_report(from_date, to_date):

    query = """
        SELECT COUNT(*) AS total_found_items
        FROM item
        WHERE type = 'found'
        AND date BETWEEN %s AND %s
    """

    return get_report_count(query, (from_date, to_date))


# 4. CLAIMS REPORT
def get_claims_report(from_date, to_date):

    query = """
        SELECT
            COUNT(*) AS total_claims,

            COALESCE(SUM(
                CASE WHEN claim_status = 'pending'
                THEN 1 ELSE 0 END
            ), 0) AS pending_claims,

            COALESCE(SUM(
                CASE WHEN claim_status = 'approved'
                THEN 1 ELSE 0 END
            ), 0) AS approved_claims,

            COALESCE(SUM(
                CASE WHEN claim_status = 'rejected'
                THEN 1 ELSE 0 END
            ), 0) AS rejected_claims

        FROM claim
        WHERE DATE(claim_date) BETWEEN %s AND %s
    """

    return get_report_count(query, (from_date, to_date))


# 5. MATCHES REPORT
def get_matches_report(from_date, to_date):

    query = """
        SELECT COUNT(*) AS matched_items
        FROM item_matches
        WHERE match_status = 'confirmed'
        AND match_date BETWEEN %s AND %s
    """

    return get_report_count(query, (from_date, to_date))


# GET TOTAL USERS COUNT
def get_total_users_count():

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT COUNT(*) AS total_users
            FROM `user`
        """)

        result = cursor.fetchone()
        return result

    finally:
        cursor.close()
        connection.close()


# GET USERS REPORT DATE-WISE
def get_users_report(from_date, to_date):

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                user_id,
                name,
                email,
                phone,
                role,
                class,
                division,
                rno,
                created_at
            FROM `user`
            WHERE DATE(created_at) BETWEEN %s AND %s
            ORDER BY created_at DESC
        """, (from_date, to_date))

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# GET TOTAL LOST ITEMS COUNT
def get_total_lost_items_count():

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT COUNT(*) AS total_lost_items
            FROM item
            WHERE type = 'lost'
        """)
        return cursor.fetchone()

    finally:
        cursor.close()
        connection.close()


# GET TOTAL FOUND ITEMS COUNT
def get_total_found_items_count():

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT COUNT(*) AS total_found_items
            FROM item
            WHERE type = 'found'
        """)
        return cursor.fetchone()

    finally:
        cursor.close()
        connection.close()


# GET TOTAL CLAIMS COUNT
def get_total_claims_count():

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT COUNT(*) AS total_claims
            FROM claim
        """)
        return cursor.fetchone()

    finally:
        cursor.close()
        connection.close()


# GET TOTAL MATCHED ITEMS COUNT
def get_total_matched_items_count():

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT COUNT(*) AS matched_items
            FROM item_matches
            WHERE match_status = 'confirmed'
        """)
        return cursor.fetchone()

    finally:
        cursor.close()
        connection.close()


# 1. GET LOST ITEMS DETAILS REPORT
def get_lost_items_details_report(from_date, to_date):

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                i.item_id,
                i.name AS item_name,
                i.category,
                i.description,
                u.name AS reported_by,
                i.location,
                i.date AS report_date,
                i.status
            FROM item i
            LEFT JOIN `user` u ON i.user_id = u.user_id
            WHERE i.type = 'lost'
            AND i.date BETWEEN %s AND %s
            ORDER BY i.date DESC
        """, (from_date, to_date))

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# 2. GET FOUND ITEMS DETAILS REPORT
def get_found_items_details_report(from_date, to_date):

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                i.item_id,
                i.name AS item_name,
                i.category,
                i.description,
                u.name AS reported_by,
                i.location,
                i.date AS report_date,
                i.status
            FROM item i
            LEFT JOIN `user` u ON i.user_id = u.user_id
            WHERE i.type = 'found'
            AND i.date BETWEEN %s AND %s
            ORDER BY i.date DESC
        """, (from_date, to_date))

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# 3. GET CLAIMS DETAILS REPORT
def get_claims_details_report(from_date, to_date):

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                c.claim_id,
                i.name AS item_name,
                claimant.name AS claimed_by,
                c.claim_date,
                c.claim_description,
                c.claim_status,
                verifier.name AS verified_by
            FROM claim c
            LEFT JOIN item i ON c.item_id = i.item_id
            LEFT JOIN `user` claimant
                ON c.user_id = claimant.user_id
            LEFT JOIN `user` verifier
                ON c.verified_by_user_id = verifier.user_id
            WHERE DATE(c.claim_date) BETWEEN %s AND %s
            ORDER BY c.claim_date DESC
        """, (from_date, to_date))

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# 4. GET MATCHES DETAILS REPORT
def get_matches_details_report(from_date, to_date):

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                m.match_id,
                lost_item.name AS lost_item_name,
                found_item.name AS found_item_name,
                lost_user.name AS lost_by,
                found_user.name AS found_by,
                m.match_date,
                m.match_status
            FROM item_matches m
            LEFT JOIN item lost_item
                ON m.lost_item_id = lost_item.item_id
            LEFT JOIN item found_item
                ON m.found_item_id = found_item.item_id
            LEFT JOIN `user` lost_user
                ON lost_item.user_id = lost_user.user_id
            LEFT JOIN `user` found_user
                ON found_item.user_id = found_user.user_id
            WHERE m.match_date BETWEEN %s AND %s
            AND m.match_status = 'confirmed'
            ORDER BY m.match_date DESC
        """, (from_date, to_date))

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()
