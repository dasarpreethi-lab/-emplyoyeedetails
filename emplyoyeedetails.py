def format_employee_details(name, emp_id, department, salary):
    """
    Accepts employee details and returns a formatted string.
    """
    return (
        f"Employee Details:\n"
        f"Name: {name}\n"
        f"Employee ID: {emp_id}\n"
        f"Department: {department}\n"
        f"Salary: {salary}"
    )


# Example usage (optional):
if __name__ == "__main__":
    print(format_employee_details("John Doe", "E123", "HR", 50000))
