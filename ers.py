"""
Employee Record System (ERS)
Course: Computational Thinking and Programming (2026CSAE100)

A beginner-friendly, menu-driven employee record program.
Features: add, view, search, update, delete, department summary,
top earners, CSV storage and one simple department salary chart.
The sample CSV contains fictional demonstration data.
"""

import csv

DATA_FILE = "employees.csv"


class Employee:
    """Stores the common details of one employee."""

    def __init__(self, emp_id, name, department, salary, experience):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary
        self.experience = experience

    def display_details(self):
        print(self.emp_id, self.name, self.department,
              self.salary, self.experience, "years")


class Manager(Employee):
    """A manager is an employee with an additional team size."""

    def __init__(self, emp_id, name, department, salary, experience, team_size):
        super().__init__(emp_id, name, department, salary, experience)
        self.team_size = team_size

    def display_details(self):
        print(self.emp_id, self.name, self.department,
              self.salary, self.experience, "years",
              "| Manager | Team size:", self.team_size)


def load_data():
    """Read employee rows from CSV and return a dictionary keyed by ID."""
    records = {}
    try:
        with open(DATA_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    if row["role"] == "Manager":
                        person = Manager(
                            row["emp_id"], row["name"], row["department"],
                            int(row["salary"]), int(row["experience"]),
                            int(row["team_size"])
                        )
                    else:
                        person = Employee(
                            row["emp_id"], row["name"], row["department"],
                            int(row["salary"]), int(row["experience"])
                        )
                    records[person.emp_id] = person
                except (ValueError, KeyError):
                    print("A row with invalid data was skipped.")
    except FileNotFoundError:
        print("Data file not found. A new file will be created when data is saved.")
    return records


def save_data(records):
    """Save all employee records to CSV."""
    fields = ["emp_id", "name", "department", "salary",
              "experience", "role", "team_size"]
    with open(DATA_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        for person in records.values():
            role = "Manager" if isinstance(person, Manager) else "Employee"
            team = person.team_size if isinstance(person, Manager) else 0
            writer.writerow({
                "emp_id": person.emp_id, "name": person.name,
                "department": person.department, "salary": person.salary,
                "experience": person.experience, "role": role,
                "team_size": team
            })


def valid_salary(value):
    return value > 0


def add_employee(records):
    emp_id = input("Employee ID: ").strip().upper()
    if not emp_id or emp_id in records:
        print("ID is empty or already exists.")
        return
    name = input("Name: ").strip()
    department = input("Department: ").strip().title()
    try:
        salary = int(input("Monthly salary (Rs.): "))
        experience = int(input("Experience (years): "))
        if not name or not department or not valid_salary(salary) or experience < 0:
            print("Please enter valid details.")
            return
        role = input("Is this employee a manager? (y/n): ").strip().lower()
        if role == "y":
            team_size = int(input("Team size: "))
            if team_size < 0:
                print("Team size cannot be negative.")
                return
            records[emp_id] = Manager(emp_id, name, department, salary,
                                      experience, team_size)
        else:
            records[emp_id] = Employee(emp_id, name, department,
                                       salary, experience)
        save_data(records)
        print("Employee added.")
    except ValueError:
        print("Salary, experience and team size must be whole numbers.")


def view_employees(records):
    if not records:
        print("No employee records available.")
        return
    for person in records.values():
        person.display_details()


def search_employee(records):
    term = input("Enter employee ID or name: ").strip().lower()
    found = False
    for person in records.values():
        if term == person.emp_id.lower() or term in person.name.lower():
            person.display_details()
            found = True
    if not found:
        print("Employee not found.")


def update_employee(records):
    emp_id = input("Enter ID to update: ").strip().upper()
    if emp_id not in records:
        print("Employee not found.")
        return
    person = records[emp_id]
    new_salary = input("New monthly salary (press Enter to keep current): ").strip()
    if new_salary:
        try:
            value = int(new_salary)
            if not valid_salary(value):
                print("Salary must be positive.")
                return
            person.salary = value
        except ValueError:
            print("Salary must be a whole number.")
            return
    save_data(records)
    print("Employee record updated.")


def delete_employee(records):
    emp_id = input("Enter ID to delete: ").strip().upper()
    if emp_id not in records:
        print("Employee not found.")
        return
    confirm = input("Confirm deletion? (y/n): ").strip().lower()
    if confirm == "y":
        del records[emp_id]
        save_data(records)
        print("Employee deleted.")
    else:
        print("Deletion cancelled.")


def department_summary(records):
    """Return count, total and average salary for each department."""
    summary = {}
    for person in records.values():
        dept = person.department
        if dept not in summary:
            summary[dept] = {"count": 0, "total": 0}
        summary[dept]["count"] += 1
        summary[dept]["total"] += person.salary

    for dept in summary:
        summary[dept]["average"] = (
            summary[dept]["total"] / summary[dept]["count"]
        )
    return summary


def show_department_summary(records):
    summary = department_summary(records)
    if not summary:
        print("No data to analyse.")
        return
    print("\nDepartment | Employees | Total salary | Average salary")
    for dept in sorted(summary):
        item = summary[dept]
        print(dept, item["count"], item["total"], round(item["average"], 2))


def top_earners(records):
    ranked = sorted(records.values(),
                    key=lambda person: person.salary, reverse=True)
    print("\nTop 3 earners:")
    for person in ranked[:3]:
        person.display_details()


def show_department_chart(records):
    """Optional chart for Activity 7; requires matplotlib."""
    summary = department_summary(records)
    if not summary:
        print("No data to display.")
        return
    try:
        import matplotlib.pyplot as plt
        departments = sorted(summary)
        averages = [summary[d]["average"] for d in departments]
        plt.bar(departments, averages)
        plt.title("Average Monthly Salary by Department")
        plt.xlabel("Department")
        plt.ylabel("Average salary (Rs.)")
        plt.tight_layout()
        plt.savefig("department_average_salary.png")
        plt.close()
        print("Chart saved as department_average_salary.png")
    except ImportError:
        print("Install matplotlib to create the chart: pip install matplotlib")


def main():
    records = load_data()
    actions = {
        "1": add_employee, "2": view_employees, "3": search_employee,
        "4": update_employee, "5": delete_employee,
        "6": show_department_summary, "7": top_earners,
        "8": show_department_chart
    }

    while True:
        print("\n===== EMPLOYEE RECORD SYSTEM =====")
        print("1. Add employee")
        print("2. View employees")
        print("3. Search employee")
        print("4. Update employee salary")
        print("5. Delete employee")
        print("6. Department salary summary")
        print("7. Top 3 earners")
        print("8. Create department salary chart")
        print("9. Save and exit")

        choice = input("Enter choice: ").strip()
        if choice == "9":
            save_data(records)
            print("Data saved. Goodbye.")
            break
        elif choice in actions:
            actions[choice](records)
        else:
            print("Invalid choice. Select a number from 1 to 9.")


if __name__ == "__main__":
    main()
