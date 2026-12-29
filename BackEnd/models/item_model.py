
from config.db_config import get_db


# ADD LOST OR FOUND ITEM
# ADD LOST OR FOUND ITEM
def add_item(data):

    connection = get_db()
    cursor = connection.cursor()

    query = """
        INSERT INTO item
        (user_id, type, name, category, description,
         location, `date`, image, latitude, longitude,
         secret_question, secret_answer)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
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
        data['longitude'],
        data.get('secret_question'),
        data.get('secret_answer')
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
               description, image, status, latitude, longitude
        FROM item
        WHERE type = 'lost'
        ORDER BY item_id DESC
    """

    cursor.execute(query)

    items = cursor.fetchall()

    cursor.close()
    connection.close()

    return items


# GET FOUND ITEMS
def get_found_items():

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT item_id, name, category, location,
               DATE_FORMAT(`date`, '%Y-%m-%d') AS date,
               description, image, status, latitude, longitude
        FROM item
        WHERE type = 'found'
        ORDER BY item_id DESC
    """

    cursor.execute(query)

    items = cursor.fetchall()

    cursor.close()
    connection.close()

    return items


# GET ALL ITEMS FOR ADMIN
def get_all_items():

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT
            i.item_id,
            i.name AS item_name,
            i.type,
            i.location,
            i.`date`,
            i.status,
            u.name AS student_name
        FROM item i
        INNER JOIN `user` u
        ON i.user_id = u.user_id
        ORDER BY i.item_id DESC
    """

    cursor.execute(query)

    items = cursor.fetchall()

    cursor.close()
    connection.close()

    return items


# GET STUDENT ID OF CLAIM
def get_claim_user_id(claim_id):

    connection = get_db()
    cursor = connection.cursor()

    query = """
        SELECT user_id
        FROM claim
        WHERE claim_id = %s
    """

    cursor.execute(query, (claim_id,))

    result = cursor.fetchone()

    cursor.close()
    connection.close()

    if result:
        return result[0]

    return None


# GET LOGGED-IN STUDENT DASHBOARD ITEMS
def get_student_dashboard_items(user_id):

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    # GET LOGGED-IN STUDENT NAME
    student_query = """
        SELECT name
        FROM `user`
        WHERE user_id = %s
    """

    cursor.execute(student_query, (user_id,))
    student = cursor.fetchone()

    # GET LATEST 3 LOST ITEMS OF LOGGED-IN STUDENT
    lost_query = """
        SELECT item_id, user_id, name, category, location,
               DATE_FORMAT(`date`, '%Y-%m-%d') AS date,
               description, image, status
        FROM item
        WHERE type = 'lost' AND user_id = %s
        ORDER BY item_id DESC
        LIMIT 3
    """

    cursor.execute(lost_query, (user_id,))
    lost_items = cursor.fetchall()

    # GET LATEST 3 FOUND ITEMS OF LOGGED-IN STUDENT
    found_query = """
        SELECT item_id, user_id, name, category, location,
               DATE_FORMAT(`date`, '%Y-%m-%d') AS date,
               description, image, status
        FROM item
        WHERE type = 'found' AND user_id = %s
        ORDER BY item_id DESC
        LIMIT 3
    """

    cursor.execute(found_query, (user_id,))
    found_items = cursor.fetchall()

    # GET LOGGED-IN STUDENT TOTAL COUNTS
    count_query = """
        SELECT
            SUM(CASE
                WHEN type = 'lost' THEN 1 ELSE 0
            END) AS lost_count,

            SUM(CASE
                WHEN type = 'found' THEN 1 ELSE 0
            END) AS found_count,

            SUM(CASE
                WHEN status = 'Pending' OR status IS NULL
                THEN 1 ELSE 0
            END) AS pending_count,

            SUM(CASE
                WHEN status IN ('Matched', 'Returned')
                THEN 1 ELSE 0
            END) AS returned_count

        FROM item
        WHERE user_id = %s
    """

    cursor.execute(count_query, (user_id,))
    counts = cursor.fetchone()

    cursor.close()
    connection.close()

    # RETURN DASHBOARD DATA
    return {
        "student_name": student["name"] if student else "Student",
        "lost_items": lost_items,
        "found_items": found_items,
        "lost_count": counts["lost_count"] or 0,
        "found_count": counts["found_count"] or 0,
        "pending_count": counts["pending_count"] or 0,
        "returned_count": counts["returned_count"] or 0
    }
