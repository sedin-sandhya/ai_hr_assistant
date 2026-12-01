
import sqlite3

DB_NAME = "hr_assistant.db"


def insert_sample_data():
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    # Insert employees
    employees = [
        ("EMP001", "Sandhya"),
        ("EMP002", "Rahul")
    ]

    cursor.executemany("""
        INSERT OR IGNORE INTO employees (employee_id, name)
        VALUES (?, ?)
    """, employees)

    # Insert overtime records
    overtime_records = [
        ("EMP001", "2026-11-03", 5),
        ("EMP001", "2026-11-10", 8),
        ("EMP001", "2026-11-17", 4),
        ("EMP001", "2026-11-24", 6),
        ("EMP002", "2026-11-05", 3)
    ]

    cursor.executemany("""
        INSERT INTO overtime_records
        (employee_id, overtime_date, hours)
        VALUES (?, ?, ?)
    """, overtime_records)

    connection.commit()
    connection.close()

    print("Sample data inserted successfully!")


if __name__ == "__main__":
    insert_sample_data()
