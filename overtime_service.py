from database import get_db_connection

def get_employee_overtime(employee_id, start_date, end_date):

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT e.employee_id, e.name, o.overtime_date, o.hours FROM employees e join overtime_records o
        WHERE e.employee_id = ? AND o.overtime_date BETWEEN ? AND ?
        ORDER BY o.overtime_date
    """, (employee_id, start_date, end_date))

    records = cursor.fetchall()
    connection.close()

    return [dict(record) for record in records]

def calculate_total_overtime(records):

    total_hours = 0;
    for record in records:
        total_hours += record["hours"]

    return total_hours
