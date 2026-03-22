import sqlite3
import jinja2   

from jinja2 import Template

# 1. FETCH DATA FROM DATABASE
def get_sales_data():
    # Use 'with' to automatically close the connection when done
    with sqlite3.connect('business_data.db') as conn:
        # row_factory lets us use row['column_name'] instead of row[0]
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        # Calculate 'Total' on the fly using SQL math
        query = """
            SELECT product_name, units_sold, price_per_unit, 
            (units_sold * price_per_unit) AS total_revenue 
            FROM sales
        """
        cursor.execute(query)
        return cursor.fetchall()

# 2. DEFINE THE HTML TEMPLATE
# The {% ... %} tags are for logic (loops/ifs)
# The {{ ... }} tags are for printing data

html_template_string = """
<!DOCTYPE html>
<html>
<head>
    <style>
        body { font-family: sans-serif; margin: 40px; }
        table { width: 100%; border-collapse: collapse; }
        th, td { border: 1px solid #ddd; padding: 12px; }
        th { background-color: #4CAF50; color: white; }
        .total-row { font-weight: bold; background-color: #eee; }
    </style>
</head>
<body>
    <h1>Business Sales Report</h1>
    <table>
        <thead>
            <tr>
                <th>Product Name</th>
                <th>Units Sold</th>
                <th>Unit Price</th>
                <th>Revenue</th>
            </tr>
        </thead>
        <tbody>
            {% for item in sales %}
            <tr>
                <td>{{ item['product_name'] }}</td>
                <td>{{ item['units_sold'] }}</td>
                <td>${{ "{:,.2f}".format(item['price_per_unit']) }}</td>
                <td>${{ "{:,.2f}".format(item['total_revenue']) }}</td>
            </tr>
            {% endfor %}
        </tbody>
        <tfoot>
            <tr class="total-row">
                <td colspan="3" style="text-align: right;">Grand Total:</td>
                <td>${{ "{:,.2f}".format(grand_total) }}</td>
            </tr>
        </tfoot>
    </table>
</body>
</html>
"""

# 3. RENDER THE REPORT
def generate_html():
    # Get the data from SQLite
    data = get_sales_data()
    
    # Calculate the grand total here in Python
    # This sums up the 'total_revenue' column from every row
    total_sum = sum(row['total_revenue'] for row in data)
    
    # Initialize the Template
    template = Template(html_template_string)
    
    # Pass BOTH 'sales' AND 'grand_total' to the template
    rendered_html = template.render(sales=data, grand_total=total_sum)
    
    with open("sales_report.html", "w") as f:
        f.write(rendered_html)
    
    print("Report generated successfully!")

if __name__ == "__main__":
    generate_html()