from database.db_connection import get_connection

def create_sale(customer_id, items):
    conn = get_connection()
    cur = conn.cursor()

    total = sum(qty * price for _, qty, price in items)

    cur.execute(
        "INSERT INTO sales (customer_id, total_amount) VALUES (%s,%s)",
        (customer_id, total)
    )
    sale_id = cur.lastrowid

    for product_id, qty, price in items:
        cur.execute(
            "INSERT INTO sale_items (sale_id, product_id, quantity, price) VALUES (%s,%s,%s,%s)",
            (sale_id, product_id, qty, price)
        )
        cur.execute(
            "UPDATE products SET quantity = quantity - %s WHERE product_id = %s",
            (qty, product_id)
        )

    conn.commit()
    conn.close()
