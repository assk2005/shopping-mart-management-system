from database.db_connection import get_connection

def add_customer(name, mobile):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO customers (name, mobile) VALUES (%s,%s)",
        (name, mobile)
    )
    conn.commit()
    conn.close()

def get_customers():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT customer_id, name FROM customers")
    data = cur.fetchall()
    conn.close()
    return data
