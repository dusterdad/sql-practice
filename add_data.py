import sqlite3

def add_new_sales(data_list):
    conn = sqlite3.connect('business_data.db')
    cursor = conn.cursor()

    # Use INSERT OR IGNORE if you want to prevent duplicates 
    # (Only works if you set 'product_name' to UNIQUE in your setup)
    query = 'INSERT INTO sales (product_name, units_sold, price_per_unit) VALUES (?, ?, ?)'
    
    try:
        cursor.executemany(query, data_list)
        conn.commit()
        print(f"Successfully added {cursor.rowcount} new rows!")
    except sqlite3.Error as e:
        print(f"An error occurred: {e}")
    finally:
        conn.close()

# New data to add
new_inventory = [
    ('Laser Printer', 5, 125.00),
    ('Mouse', 15, 19.99),
    ('HDMI Cable', 12, 10.50),
    ('Monitor', 12, 229.99),
    ('Fan', 16, 23.99)
]

add_new_sales(new_inventory)