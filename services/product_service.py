from database.db_connection import get_connection

def add_product(name, category, price, quantity):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO products (name, category, price, quantity) VALUES (%s,%s,%s,%s)",
        (name, category, price, quantity)
    )
    conn.commit()
    conn.close()

def get_all_products():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM products")
    data = cur.fetchall()
    conn.close()
    return data

def get_products_for_billing():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT product_id,name,price,quantity FROM products WHERE quantity > 0")
    data = cur.fetchall()
    conn.close()
    return data
