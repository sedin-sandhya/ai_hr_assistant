
import sqlite3

DB_NAME = "hr_assistant.db"

def get_db_connection():
    connection = sqlite3.connect(DB_NAME)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    return connection

def create_tables():
    connection = sqlite3.connect(DB_NAME)

    # Enable foreign key validation
    connection.execute("PRAGMA foreign_keys = ON")

    cursor = connection.cursor()

    # Employee table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            employee_id TEXT PRIMARY KEY,
            name TEXT NOT NULL
        )
    """)

    # Overtime records table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS overtime_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_id TEXT NOT NULL,
            overtime_date TEXT NOT NULL,
            hours REAL NOT NULL,
            FOREIGN KEY (employee_id)
                REFERENCES employees(employee_id)
        )
    """)

    connection.commit()
    connection.close()

    print("Database tables created successfully!")


if __name__ == "__main__":
    create_tables()
