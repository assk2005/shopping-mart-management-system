from database.db_connection import get_connection

def authenticate(username, password):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT user_id, role FROM users WHERE username=%s AND password=%s",
        (username, password)
    )
    user = cur.fetchone()
    conn.close()
    return user
