# Python SQLite Data Processing Pipeline

This project is a simple data processing pipeline that demonstrates how to use Python and SQLite to manage and report on sales data.

## Features

- **Database Initialization**: Sets up a SQLite database with a `sales` table.
- **Data Insertion**: Adds new sales data to the database.
- **Data Cleaning**: Removes duplicate entries to maintain data quality.
- **HTML Report Generation**: Generates a formatted HTML report from the database using Jinja2 templates.

## Setup

1.  **Clone the repository (or download the files).**

2.  **Create a virtual environment:**
    ```bash
    python -m venv .venv
    ```

3.  **Activate the virtual environment:**
    -   Windows:
        ```bash
        .venv\Scripts\activate
        ```
    -   macOS/Linux:
        ```bash
        source .venv/bin/activate
        ```

4.  **Install the required packages:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

The scripts are meant to be run in a specific order to set up the database, add data, clean it, and generate the final report.

1.  **Initialize the database and table:**
    ```bash
    python setup.py
    ```

2.  **Add new sales data:**
    ```bash
    python add_data.py
    ```

3.  **Remove any duplicate records:**
    ```bash
    python remove_duplicates.py
    ```

4.  **Generate the HTML sales report:**
    ```bash
    python generate_report.py
    ```
    This will create a `sales_report.html` file in the project directory.

## Future Plans

-   Modify the `add_data.py` script to read data from an `.xlsx` Excel file instead of using a hardcoded list. This will involve using a library like Pandas or openpyxl to parse the Excel file and then load its contents into the database.
