from overtime_service import (get_employee_overtime, calculate_total_overtime)

from llm_service import generate_overtime_response

records = get_employee_overtime("EMP001", "2026-11-01", "2026-11-30")

print("\n--- OVERTIME RECORDS FOR EMP001 ---")
for record in records:
    print(record)

hours = calculate_total_overtime(records)
print("\n--- TOTAL HOURS --- ", hours)

employee_name = records[0]["name"]
answer = generate_overtime_response(employee_name, hours)

print("\n AI HR Assistant: ")
print(answer)
