
from config.db_config import get_db
from models.item_status_model import add_status_history


# ADD CLAIM
def add_claim(user_id, item_id, description, secret_answer):

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    try:

        # CHECK FOUND ITEM
        query = """
            SELECT user_id, status
            FROM item
            WHERE item_id = %s AND type = 'found'
        """

        cursor.execute(query, (item_id,))
        item = cursor.fetchone()

        if item is None:
            return {"status": "not_found"}

        if item['user_id'] == user_id:
            return {"status": "own_item"}

        if item['status'] == 'Returned':
            return {"status": "already_returned"}

        # GET RELATED LOST ITEM SECRET ANSWER
        query = """
            SELECT
                l.secret_question,
                l.secret_answer
            FROM item_matches m
            JOIN item l
            ON m.lost_item_id = l.item_id
            WHERE m.found_item_id = %s
            AND m.match_status = 'confirmed'
            LIMIT 1
        """

        cursor.execute(query, (item_id,))
        lost_item = cursor.fetchone()

        if lost_item is None:
            return {"status": "no_match"}

        # VERIFY SECRET ANSWER
        correct_answer = (lost_item['secret_answer'] or '').strip().lower()
        entered_answer = secret_answer.strip().lower()

        if not correct_answer or entered_answer != correct_answer:
            return {"status": "wrong_answer"}

        # INSERT CLAIM
        insert_query = """
            INSERT INTO claim
            (user_id, item_id, claim_description, secret_answer)
            VALUES (%s, %s, %s, %s)
        """

        cursor.execute(
            insert_query,
            (user_id, item_id, description, secret_answer)
        )

        connection.commit()

        return {
            "status": "success",
            "claim_id": cursor.lastrowid
        }

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


# GET SECRET QUESTION FOR CLAIM FORM
def get_claim_secret_question(item_id):

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    try:

        query = """
            SELECT l.secret_question
            FROM item_matches m
            JOIN item l
            ON m.lost_item_id = l.item_id
            WHERE m.found_item_id = %s
            AND m.match_status = 'confirmed'
            LIMIT 1
        """

        cursor.execute(query, (item_id,))

        return cursor.fetchone()

    finally:
        cursor.close()
        connection.close()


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

        return cursor.fetchall()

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
                i.status AS item_status,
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

        return cursor.fetchall()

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
            ORDER BY c.claim_date DESC
        """

        cursor.execute(query)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# GET COMPLETE CLAIM HISTORY FOR ADMIN
def get_all_claim_history():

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
                c.verified_by_user_id,
                i.name AS item_name,
                i.category,
                i.location,
                i.status AS item_status,
                u.name AS student_name,
                admin.name AS admin_name
            FROM claim c
            INNER JOIN item i
            ON c.item_id = i.item_id
            INNER JOIN `user` u
            ON c.user_id = u.user_id
            LEFT JOIN `user` admin
            ON c.verified_by_user_id = admin.user_id
            ORDER BY c.claim_date DESC
        """

        cursor.execute(query)

        return cursor.fetchall()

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
            SELECT c.item_id, i.status
            FROM claim c
            INNER JOIN item i
            ON c.item_id = i.item_id
            WHERE c.claim_id = %s
            AND c.claim_status = 'pending'
            AND i.type = 'found'
        """

        cursor.execute(query, (claim_id,))
        result = cursor.fetchone()

        if result is None:
            return 0

        item_id = result[0]
        item_status = result[1]

        if item_status == 'Returned':
            return 0

        # CHECK ANOTHER APPROVED CLAIM
        query = """
            SELECT claim_id
            FROM claim
            WHERE item_id = %s
            AND claim_status = 'approved'
            AND claim_id != %s
        """

        cursor.execute(query, (item_id, claim_id))

        if cursor.fetchone():
            return 0

        # APPROVE CLAIM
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

                add_status_history(
                    cursor,
                    lost_item_id,
                    old_status,
                    'Returned',
                    admin_id,
                    'Related item handover completed by admin'
                )

        # UPDATE CLAIM STATUS
        cursor.execute(
            """
            UPDATE claim
            SET claim_status = 'returned'
            WHERE claim_id = %s
            AND claim_status = 'approved'
            """,
            (claim_id,)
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

