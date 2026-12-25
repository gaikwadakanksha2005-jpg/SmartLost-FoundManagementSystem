
from config.db_config import get_db
from models.item_status_model import add_status_history


# ADD CLAIM
def add_claim(user_id, item_id, description):

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT user_id
        FROM item
        WHERE item_id = %s AND type = 'found'
    """

    cursor.execute(query, (item_id,))
    item = cursor.fetchone()

    if item is None:
        cursor.close()
        connection.close()
        return {"status": "not_found"}

    if item['user_id'] == user_id:
        cursor.close()
        connection.close()
        return {"status": "own_item"}

    insert_query = """
        INSERT INTO claim
        (user_id, item_id, claim_description)
        VALUES (%s, %s, %s)
    """

    cursor.execute(insert_query, (user_id, item_id, description))

    connection.commit()
    claim_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return {
        "status": "success",
        "claim_id": claim_id
    }


# GET CLAIMS OF LOGGED-IN STUDENT
def get_my_claims(user_id):

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    try:

        
        query = """
            SELECT
                c.claim_id,
                c.user_id,
                c.item_id,
                c.claim_date,
                c.claim_description,
                c.claim_status,
                i.name AS item_name,
                i.category,
                i.location,
                i.`date` AS item_date,
                i.image,
                i.status AS item_status
            FROM claim c
            INNER JOIN item i
            ON c.item_id = i.item_id
            WHERE c.user_id = %s
            ORDER BY c.claim_id DESC
        """

        cursor.execute(query, (user_id,))
        claims = cursor.fetchall()

        return claims

    finally:

        cursor.close()
        connection.close()


# GET ALL PENDING CLAIMS FOR ADMIN
def get_all_claims():

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    try:

        query = """
            SELECT
                c.claim_id,
                c.user_id,
                c.item_id,
                c.claim_date,
                c.claim_description,
                c.claim_status,
                i.name AS item_name,
                i.category,
                i.location,
                i.image,
                u.name AS student_name
            FROM claim c
            INNER JOIN item i
            ON c.item_id = i.item_id
            INNER JOIN `user` u
            ON c.user_id = u.user_id
            WHERE c.claim_status = 'pending'
            ORDER BY c.claim_date DESC
        """

        cursor.execute(query)
        claims = cursor.fetchall()

        return claims

    finally:

        cursor.close()
        connection.close()


# GET ALL APPROVED CLAIMS FOR ADMIN
def get_approved_claims():

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    try:

        query = """
            SELECT
                c.claim_id,
                c.user_id,
                c.item_id,
                c.claim_date,
                c.claim_description,
                c.claim_status,
                i.name AS item_name,
                i.category,
                i.location,
                i.image,
                i.status AS item_status,
                u.name AS student_name
            FROM claim c
            INNER JOIN item i
            ON c.item_id = i.item_id
            INNER JOIN `user` u
            ON c.user_id = u.user_id
            WHERE c.claim_status = 'approved'
            AND i.status != 'Returned'
            ORDER BY c.claim_date DESC
        """

        cursor.execute(query)
        claims = cursor.fetchall()

        return claims

    finally:

        cursor.close()
        connection.close()


# APPROVE CLAIM
def approve_claim(claim_id, admin_id):

    connection = get_db()
    cursor = connection.cursor()

    try:

        # CHECK PENDING CLAIM
        query = """
            SELECT claim_id
            FROM claim
            WHERE claim_id = %s
            AND claim_status = 'pending'
        """

        cursor.execute(query, (claim_id,))
        result = cursor.fetchone()

        if result is None:
            return 0

        # UPDATE ONLY CLAIM STATUS
        query = """
            UPDATE claim
            SET claim_status = 'approved',
                verified_by_user_id = %s
            WHERE claim_id = %s
            AND claim_status = 'pending'
        """

        cursor.execute(query, (admin_id, claim_id))

        connection.commit()

        return cursor.rowcount

    except Exception:

        connection.rollback()
        raise

    finally:

        cursor.close()
        connection.close()


# COMPLETE HANDOVER
def complete_handover(claim_id, admin_id):

    connection = get_db()
    cursor = connection.cursor()

    try:

        # GET APPROVED CLAIM AND FOUND ITEM
        query = """
            SELECT
                c.item_id,
                i.status
            FROM claim c
            INNER JOIN item i
            ON c.item_id = i.item_id
            WHERE c.claim_id = %s
            AND c.claim_status = 'approved'
            AND i.type = 'found'
        """

        cursor.execute(query, (claim_id,))
        result = cursor.fetchone()

        if result is None:
            return 0

        found_item_id = result[0]
        found_old_status = result[1]

        # CHECK WHETHER ALREADY RETURNED
        if found_old_status == 'Returned':
            return 0

        # UPDATE FOUND ITEM STATUS
        cursor.execute(
            """
            UPDATE item
            SET status = 'Returned'
            WHERE item_id = %s
            """,
            (found_item_id,)
        )

        # SAVE FOUND ITEM HISTORY
        add_status_history(
            cursor,
            found_item_id,
            found_old_status,
            'Returned',
            admin_id,
            'Item handover completed by admin'
        )

        # GET RELATED LOST ITEMS
        query = """
            SELECT i.item_id, i.status
            FROM item i
            JOIN item_matches m
            ON i.item_id = m.lost_item_id
            WHERE m.found_item_id = %s
        """

        cursor.execute(query, (found_item_id,))
        lost_items = cursor.fetchall()

        # UPDATE RELATED LOST ITEMS
        for item in lost_items:

            lost_item_id = item[0]
            old_status = item[1]

            if old_status != 'Returned':

                cursor.execute(
                    """
                    UPDATE item
                    SET status = 'Returned'
                    WHERE item_id = %s
                    """,
                    (lost_item_id,)
                )

                # SAVE LOST ITEM HISTORY
                add_status_history(
                    cursor,
                    lost_item_id,
                    old_status,
                    'Returned',
                    admin_id,
                    'Related item handover completed by admin'
                )

        connection.commit()

        return 1

    except Exception:

        connection.rollback()
        raise

    finally:

        cursor.close()
        connection.close()


# REJECT CLAIM
def reject_claim(claim_id, admin_id):

    connection = get_db()
    cursor = connection.cursor()

    try:

        query = """
            UPDATE claim
            SET claim_status = 'rejected',
                verified_by_user_id = %s
            WHERE claim_id = %s
            AND claim_status = 'pending'
        """

        cursor.execute(query, (admin_id, claim_id))

        connection.commit()

        return cursor.rowcount

    except Exception:

        connection.rollback()
        raise

    finally:

        cursor.close()
        connection.close()


# GET STUDENT ID OF CLAIM
def get_claim_user_id(claim_id):

    connection = get_db()
    cursor = connection.cursor()

    try:

        query = """
            SELECT user_id
            FROM claim
            WHERE claim_id = %s
        """

        cursor.execute(query, (claim_id,))
        result = cursor.fetchone()

        if result:
            return result[0]

        return None

    finally:

        cursor.close()
        connection.close()
