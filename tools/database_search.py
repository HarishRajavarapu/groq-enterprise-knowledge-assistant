
import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
EMPLOYEE_FILE = PROJECT_ROOT / "knowledge_base" / "employees.json"


def search_employees(query):
    """
    Search the demonstration employee database.
    """

    if not query or not query.strip():
        return []

    with open(EMPLOYEE_FILE, "r", encoding="utf-8") as file:
        employees = json.load(file)

    query = query.strip().lower()

    results = []

    for employee in employees:
        searchable_text = " ".join(
            str(value) for value in employee.values()
        ).lower()

        if query in searchable_text:
            results.append(employee)

    return results


if __name__ == "__main__":
    search_query = input(
        "Enter employee name, ID, department, or location: "
    )

    results = search_employees(search_query)

    print("\nEmployee Search Results")
    print("=" * 40)

    if results:
        for employee in results:
            for key, value in employee.items():
                print(f"{key}: {value}")
            print("-" * 40)
    else:
        print("No matching employee records found.")
