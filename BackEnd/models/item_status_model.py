
from config.db_config import get_db


# ADD ITEM STATUS HISTORY
def add_status_history(
    cursor,
    item_id,
    old_status,
    new_status,
    updated_by_user_id,
    remarks
):

    query = """
        INSERT INTO item_status_history
        (
            item_id,
            old_status,
            new_status,
            updated_by_user_id,
            remarks
        )
        VALUES (%s, %s, %s, %s, %s)
    """

    cursor.execute(query, (
        item_id,
        old_status,
        new_status,
        updated_by_user_id,
        remarks
    ))


# GET ITEM STATUS HISTORY
def get_item_status_history(item_id):

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT
            h.history_id,
            h.item_id,
            h.old_status,
            h.new_status,
            h.updated_by_user_id,
            u.name AS updated_by_name,
            h.remarks,
            h.updated_at

        FROM item_status_history h

        LEFT JOIN `user` u
        ON h.updated_by_user_id = u.user_id

        WHERE h.item_id = %s

        ORDER BY h.history_id DESC
    """

    cursor.execute(query, (item_id,))

    history = cursor.fetchall()

    cursor.close()
    connection.close()

    return history
