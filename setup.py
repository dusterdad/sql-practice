import sqlite3

# 1. Setup & Connection
conn = sqlite3.connect('business_data.db')
conn.row_factory = sqlite3.Row 
cursor = conn.cursor()

# 2. Create Table (Fixed spelling: product_name)
cursor.execute('''
    CREATE TABLE IF NOT EXISTS sales (
        id INTEGER PRIMARY KEY AUTOINCREMENT,           
        product_name TEXT NOT NULL,
        units_sold INTEGER NOT NULL,
        price_per_unit REAL NOT NULL
    )
''')

# 3. Insert Data
sales_data = [
    ('Widget A', 100, 9.99),
    ('Widget B', 150, 14.99),
    ('Widget C', 200, 19.99)
]

# Using IGNORE or checking if data exists prevents duplicates every time you run the script
cursor.executemany('INSERT INTO sales (product_name, units_sold, price_per_unit) VALUES (?, ?, ?)', sales_data)
conn.commit() # IMPORTANT: This saves your changes!

# 4. Fetch and View
cursor.execute("SELECT * FROM sales")
rows = cursor.fetchall()

print(f"{'ID':<4} | {'Product':<15} | {'Sold':<5} | {'Price':<8}")
print("-" * 40)

for row in rows:
    # Now this matches the table definition
    print(f"{row['id']:<4} | {row['product_name']:<15} | {row['units_sold']:<5} | ${row['price_per_unit']:<8}")

conn.close()