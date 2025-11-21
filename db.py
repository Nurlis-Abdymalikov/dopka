import sqlite3

def get_connection():
    return sqlite3.connect("shop.db")

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            category TEXT,
            in_stock INTEGER DEFAULT 0
        )
    ''')
    conn.commit()
    conn.close()



def add_product(name, price, category, in_stock):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO products (name, price, category, in_stock) VALUES (?, ?, ?, ?)",
        (name, price, category, in_stock)
    )
    conn.commit()
    conn.close()

def load_products():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, price, category, in_stock FROM products ORDER BY id")
    result = cursor.fetchall()
    conn.close()
    return result

def update_product(product_id, name, price, category, in_stock):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE products SET name = ?, price = ?, category = ?, in_stock = ? WHERE id = ?",
        (name, price, category, in_stock, product_id)
    )
    conn.commit()
    conn.close()

def delete_product(product_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM products WHERE id = ?", (product_id,))
    conn.commit()
    conn.close()
