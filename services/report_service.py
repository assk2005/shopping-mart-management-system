from database.db_connection import get_connection

def daily_sales():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT DATE(sale_date), SUM(total_amount)
        FROM sales
        GROUP BY DATE(sale_date)
        ORDER BY DATE(sale_date) DESC
    """)
    data = cur.fetchall()
    conn.close()
    return data

def monthly_sales():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT DATE_FORMAT(sale_date,'%Y-%m'), SUM(total_amount)
        FROM sales
        GROUP BY DATE_FORMAT(sale_date,'%Y-%m')
        ORDER BY DATE_FORMAT(sale_date,'%Y-%m') DESC
    """)
    data = cur.fetchall()
    conn.close()
    return data

def best_selling_products():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT p.name, SUM(si.quantity) AS total_sold
        FROM sale_items si
        JOIN products p ON si.product_id = p.product_id
        GROUP BY p.name
        ORDER BY total_sold DESC
    """)
    data = cur.fetchall()
    conn.close()
    return data
