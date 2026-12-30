
from config.db_config import get_db


# ADD NOTIFICATION
def add_notification(user_id, sender_id, message):

    connection = get_db()
    cursor = connection.cursor()

    query = """
        INSERT INTO notification
        (user_id, sender_id, message)
        VALUES (%s, %s, %s)
    """

    cursor.execute(query, (user_id, sender_id, message))

    connection.commit()

    cursor.close()
    connection.close()


# GET NOTIFICATIONS FOR USER
def get_notifications(user_id):

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT
            notification_id,
            user_id,
            sender_id,
            message,
            created_at,
            is_read
        FROM notification
        WHERE user_id = %s
        ORDER BY created_at DESC
    """

    cursor.execute(query, (user_id,))

    notifications = cursor.fetchall()

    cursor.close()
    connection.close()

    return notifications


# MARK NOTIFICATION AS READ
def mark_notification_read(notification_id, user_id):

    connection = get_db()
    cursor = connection.cursor()

    query = """
        UPDATE notification
        SET is_read = TRUE
        WHERE notification_id = %s
        AND user_id = %s
    """

    cursor.execute(query, (notification_id, user_id))

    connection.commit()

    result = cursor.rowcount

    cursor.close()
    connection.close()

    return result
# GET ALL ADMIN USER IDS
def get_admin_ids():

    connection = get_db()
    cursor = connection.cursor()

    query = """
        SELECT user_id
        FROM `user`
        WHERE role = 'admin'
    """

    cursor.execute(query)

    admins = cursor.fetchall()

    cursor.close()
    connection.close()

    return admins