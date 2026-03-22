import sqlite3

with sqlite3.connect('business_data.db') as conn:
    cursor = conn.cursor()
    
    # This logic deletes rows where there is another row 
    # with the same name but a smaller ID.
    cursor.execute('''
        DELETE FROM sales 
        WHERE id NOT IN (
            SELECT MIN(id) 
            FROM sales 
            GROUP BY product_name
        )
    ''')
    
    print(f"Removed {conn.total_changes} duplicate rows.")
    conn.commit()