
from config.db_config import get_db


# ADD LOST OR FOUND ITEM
def add_item(data):

    connection = get_db()
    cursor = connection.cursor()

    query = """
        INSERT INTO item
        (user_id, type, name, category, description,
         location, `date`, image, latitude, longitude)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        data['user_id'],
        data['type'],
        data['name'],
        data['category'],
        data['description'],
        data['location'],
        data['date'],
        data['image'],
        data['latitude'],
        data['longitude']
    )

    cursor.execute(query, values)

    connection.commit()

    item_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return item_id



# GET LOST ITEMS
def get_lost_items():

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT item_id, name, category, location,
               DATE_FORMAT(`date`, '%Y-%m-%d') AS date,
               description, image, status
        FROM item
        WHERE type = 'lost'
        ORDER BY item_id DESC
    """

    cursor.execute(query)

    items = cursor.fetchall()

    cursor.close()
    connection.close()

    return items


# Get Found Items
def get_found_items():

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT item_id, name, category, location,
               DATE_FORMAT(`date`, '%Y-%m-%d') AS date,
               description, image, status
        FROM item
        WHERE type = 'found'
        ORDER BY item_id DESC
    """

    cursor.execute(query)

    items = cursor.fetchall()

    cursor.close()
    connection.close()

    return items
