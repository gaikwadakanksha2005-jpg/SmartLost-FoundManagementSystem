
from config.db_config import get_db
from models.item_status_model import add_status_history


    # FIND POSSIBLE MATCHES
def create_matches():

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    try:

        query = """
            SELECT
                l.item_id AS lost_item_id,
                f.item_id AS found_item_id
            FROM item l
            JOIN item f
            ON LOWER(l.category) = LOWER(f.category)
            AND LOWER(l.location) = LOWER(f.location)
            WHERE l.type = 'lost'
            AND f.type = 'found'
            AND l.user_id != f.user_id
            AND l.status = 'Pending'
            AND f.status = 'Pending'
        """

        cursor.execute(query)
        items = cursor.fetchall()

        for item in items:

            check_query = """
                SELECT match_id
                FROM item_matches
                WHERE lost_item_id = %s
                AND found_item_id = %s
            """

            cursor.execute(check_query, (
                item['lost_item_id'],
                item['found_item_id']
            ))

            existing = cursor.fetchone()

            if existing is None:

                insert_query = """
                    INSERT INTO item_matches
                    (lost_item_id, found_item_id, match_date, match_status)
                    VALUES (%s, %s, NOW(), 'suggested')
                """

                cursor.execute(insert_query, (
                    item['lost_item_id'],
                    item['found_item_id']
                ))

        connection.commit()

    except Exception:

        connection.rollback()
        raise

    finally:

        cursor.close()
        connection.close()

# GET ALL MATCHES - ADMIN
def get_all_matches():

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    try:

        query = """
            SELECT
                m.match_id,
                m.match_date,
                m.match_status,

                l.item_id AS lost_item_id,
                l.name AS lost_item_name,
                l.category AS lost_category,
                l.location AS lost_location,
                l.image AS lost_image,
                lu.name AS lost_student_name,

                f.item_id AS found_item_id,
                f.name AS found_item_name,
                f.category AS found_category,
                f.location AS found_location,
                f.image AS found_image,
                fu.name AS found_student_name

            FROM item_matches m

            JOIN item l
            ON m.lost_item_id = l.item_id

            JOIN item f
            ON m.found_item_id = f.item_id

            JOIN `user` lu
            ON l.user_id = lu.user_id

            JOIN `user` fu
            ON f.user_id = fu.user_id

            ORDER BY m.match_id DESC
        """

        cursor.execute(query)
        matches = cursor.fetchall()

        return matches

    finally:

        cursor.close()
        connection.close()


# CONFIRM MATCH
def confirm_match(match_id, admin_id):

    connection = get_db()
    cursor = connection.cursor()

    try:

        # GET LOST AND FOUND ITEM IDs AND OWNERS
        query = """
            SELECT
                m.lost_item_id,
                m.found_item_id,
                l.user_id,
                f.user_id,
                l.name,
                f.name
            FROM item_matches m

            JOIN item l
            ON m.lost_item_id = l.item_id

            JOIN item f
            ON m.found_item_id = f.item_id

            WHERE m.match_id = %s
            AND m.match_status = 'suggested'
        """

        cursor.execute(query, (match_id,))
        result = cursor.fetchone()

        if result is None:
            return 0

        lost_item_id = result[0]
        found_item_id = result[1]

        lost_user_id = result[2]
        found_user_id = result[3]

        lost_item_name = result[4]
        found_item_name = result[5]

        # UPDATE MATCH STATUS
        query = """
            UPDATE item_matches
            SET match_status = 'confirmed'
            WHERE match_id = %s
        """

        cursor.execute(query, (match_id,))

        # UPDATE LOST AND FOUND ITEM STATUS
        item_ids = [lost_item_id, found_item_id]

        for item_id in item_ids:

            cursor.execute(
                "SELECT status FROM item WHERE item_id = %s",
                (item_id,)
            )

            item = cursor.fetchone()

            if item and item[0] == 'Pending':

                old_status = item[0]

                # UPDATE ITEM STATUS
                cursor.execute(
                    """
                    UPDATE item
                    SET status = 'Matched'
                    WHERE item_id = %s
                    """,
                    (item_id,)
                )

                # SAVE STATUS HISTORY
                add_status_history(
                    cursor,
                    item_id,
                    old_status,
                    'Matched',
                    admin_id,
                    'Item match confirmed by admin'
                )

        # NOTIFICATION FOR LOST ITEM OWNER
        cursor.execute(
            """
            INSERT INTO notification
            (user_id, sender_id, message)
            VALUES (%s, %s, %s)
            """,
            (
                lost_user_id,
                admin_id,
                "A match for your lost item '" +
                lost_item_name +
                "' has been confirmed by admin. Please check your Matches page."
            )
        )

        # NOTIFICATION FOR FOUND ITEM OWNER
        cursor.execute(
            """
            INSERT INTO notification
            (user_id, sender_id, message)
            VALUES (%s, %s, %s)
            """,
            (
                found_user_id,
                admin_id,
                "A match for your found item '" +
                found_item_name +
                "' has been confirmed by admin. Please check your Matches page."
            )
        )

        connection.commit()

        return 1

    except Exception:

        connection.rollback()
        raise

    finally:

        cursor.close()
        connection.close()


# GET MATCHES FOR LOGGED-IN STUDENT
def get_student_matches(user_id):

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    try:

        query = """
            SELECT
                m.match_id,
                m.match_date,
                m.match_status,

                l.item_id AS lost_item_id,
                l.name AS lost_item_name,
                l.category AS lost_category,
                l.location AS lost_location,
                l.image AS lost_image,
                lu.name AS lost_student_name,

                f.item_id AS found_item_id,
                f.name AS found_item_name,
                f.category AS found_category,
                f.location AS found_location,
                f.image AS found_image,
                fu.name AS found_student_name

            FROM item_matches m

            JOIN item l
            ON m.lost_item_id = l.item_id

            JOIN item f
            ON m.found_item_id = f.item_id

            JOIN `user` lu
            ON l.user_id = lu.user_id

            JOIN `user` fu
            ON f.user_id = fu.user_id

            WHERE l.user_id = %s
            OR f.user_id = %s

            ORDER BY m.match_id DESC
        """

        cursor.execute(query, (user_id, user_id))
        matches = cursor.fetchall()

        return matches

    finally:

        cursor.close()
        connection.close()
