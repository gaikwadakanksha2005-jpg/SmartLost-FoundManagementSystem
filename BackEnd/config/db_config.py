

import mysql.connector

def get_db():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Sonu@1234",
        database="lost_found_db"
    )

    return connection
