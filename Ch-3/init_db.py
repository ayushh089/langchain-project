import sqlite3

conn = sqlite3.connect("SalesDB/sales.db")

cursor = conn.cursor()

cursor.execute(
    """CREATE TABLE IF NOT EXISTS sales
                (id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_name TEXT,

                quantity INTEGER,

                price REAL)"""
)


cursor.execute(
    """INSERT INTO sales (product_name, quantity, price) VALUES ('Laptop', 2, 1200.00),
                ('Smartphone', 5, 800.00),
                ('Headphones', 10, 150.00)"""
)


conn.commit()
conn.close()
