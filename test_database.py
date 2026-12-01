
from database import get_db_connection

conn = get_db_connection()
cursor = conn.cursor()

# Check employees
print("\n--- EMPLOYEES ---")
cursor.execute("SELECT * FROM employees")

for row in cursor.fetchall():
    print(dict(row))

# Check overtime records
print("\n--- OVERTIME RECORDS ---")
cursor.execute("SELECT * FROM overtime_records")

for row in cursor.fetchall():
    print(dict(row))

conn.close()
