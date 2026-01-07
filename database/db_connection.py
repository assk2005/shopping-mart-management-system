import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Assk@2005",
        database="shopping_mart"
    )
