from config.db_config import get_db


# CHECK EMAIL
def check_user(email):

    connection = get_db()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM user WHERE email = %s",
        (email,)
    )

    user = cursor.fetchone()

    cursor.close()
    connection.close()

    return user


# STUDENT REGISTRATION
def register_user(data):

    connection = get_db()
    cursor = connection.cursor()

    query = """INSERT INTO user
    (name, email, password, phone, role, class, division, rno)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""

    values = (
        data['name'],
        data['email'],
        data['password'],
        data['phone'],
        'student',
        data['class'],
        data['division'],
        data['rno']
    )

    cursor.execute(query, values)
    connection.commit()

    cursor.close()
    connection.close()


# LOGIN
def login_user(email, password):

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        """SELECT user_id, name, email, role
        FROM user
        WHERE email = %s AND password = %s""",
        (email, password)
    )

    user = cursor.fetchone()

    cursor.close()
    connection.close()

    return user