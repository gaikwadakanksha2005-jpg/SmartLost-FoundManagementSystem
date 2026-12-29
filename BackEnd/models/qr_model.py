
from config.db_config import get_db


# ADD QR CODE
def add_qr(item_id, qr_value):

    connection = get_db()
    cursor = connection.cursor()

    query = """
        INSERT INTO qr_code (item_id, qr_value)
        VALUES (%s, %s)
    """

    cursor.execute(query, (item_id, qr_value))
    connection.commit()

    qr_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return qr_id


# GET QR CODE BY ITEM ID
def get_qr_by_item_id(item_id):

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT qr_id, item_id, qr_value, generated_at
        FROM qr_code
        WHERE item_id = %s
    """

    cursor.execute(query, (item_id,))
    qr = cursor.fetchone()

    cursor.close()
    connection.close()

    return qr


# UPDATE EXISTING QR CODE
def update_qr(item_id, qr_value):

    connection = get_db()
    cursor = connection.cursor()

    query = """
        UPDATE qr_code
        SET qr_value = %s
        WHERE item_id = %s
    """

    cursor.execute(query, (qr_value, item_id))

    connection.commit()

    cursor.close()
    connection.close()
