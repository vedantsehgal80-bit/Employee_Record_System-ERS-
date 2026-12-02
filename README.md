# Employee Record System (ERS)

A menu-driven Python console application for managing employee records, validating payroll inputs, and analyzing department-wise salary metrics using persistent CSV storage and Matplotlib visualizations.

**Course:** Computational Thinking and Programming (`2026CSAE100`) — B.Tech CSE (Semester 1)  
**Institution:** School of Computer Science Engineering and Technology, Bennett University  
**Batch / Section:** 08 / S4 (Academic Year 2026–27)

---

## Key Features

- **Persistent CSV Storage (`load_data`, `save_data`):** Automatically loads employee records from `employees.csv` on startup and saves changes to disk after every modification.
- **Full CRUD Operations:**
  - **Add Employee (`add_employee`):** Supports both regular `Employee` and `Manager` roles with duplicate ID prevention and strict input validation.
  - **View Employees (`view_employees`):** Displays all staff records using polymorphic `display_details()` methods.
  - **Search Employee (`search_employee`):** Case-insensitive lookup by exact Employee ID or partial Name substring.
  - **Update Salary (`update_employee`):** Modifies monthly salary with positive integer validation.
  - **Delete Employee (`delete_employee`):** Safely removes records after explicit `(y/n)` user confirmation.
- **Department Salary Analytics (`department_summary`, `show_department_summary`):** Computes employee headcount, total monthly payroll, and average salary per department.
- **Top 3 Earners Ranking (`top_earners`):** Sorts employee records in descending order of salary to display the top three highest earners.
- **Salary Visualization (`show_department_chart`):** Generates and exports a bar chart (`department_average_salary.png`) comparing average monthly salaries across departments using Matplotlib.

---

## Project Structure

```text
├── ers_simple.py                  # Main Python source code (OOP models, CRUD, analytics, CLI)
├── employees.csv                  # Sample dataset with 10 fictional employee & manager records
├── requirements.txt               # Python package dependencies (matplotlib)
├── .gitignore                     # Ignores __pycache__, virtual environments, and generated charts
└── README.md                      # Project documentation
```

---

## Getting Started

### Prerequisites
- Python 3.8 or higher
- `matplotlib` library (for generating the department salary bar chart)

### Installation & Running

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/<your-repo-name>.git
   cd <your-repo-name>
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   *(Or run `pip install matplotlib` directly.)*

3. **Run the application:**
   ```bash
   python ers_simple.py
   ```

---

## Menu Options

```text
===== EMPLOYEE RECORD SYSTEM =====
1. Add employee
2. View employees
3. Search employee
4. Update employee salary
5. Delete employee
6. Department salary summary
7. Top 3 earners
8. Create department salary chart
9. Save and exit
```

---

## Sample Dataset & Analytics Output

Using the included 10-record sample dataset (`employees.csv`), Option 6 produces the following departmental summary:

| Department | Employees | Total Monthly Salary (Rs.) | Average Salary (Rs.) |
| :--- | :---: | :---: | :---: |
| **Finance** | 1 | 55,000 | 55,000.00 |
| **HR** | 2 | 75,000 | 37,500.00 |
| **IT** | 3 | 1,82,000 | 60,666.67 |
| **Operations** | 2 | 83,000 | 41,500.00 |
| **Sales** | 2 | 90,000 | 45,000.00 |
| **Overall Total / Mean** | **10** | **4,85,000** | **48,500.00** |

---

## Team Members & Contributions

| Name | Enrollment No. | Role & Module Contributions |
| :--- | :--- | :--- |
| **Hardik Kapoor** (Team Lead) | `S26CSEU0261` | Project coordination, `main()` menu loop, CSV persistence (`load_data`, `save_data`), and schema design |
| **Siddharth Chauhan** | `S26CSEU0273` | Display & search modules (`view_employees`, case-insensitive `search_employee`), console verification |
| **Satvik Kapoor** | `S26CSEU0255` | Record CRUD & input validation (`add_employee`, `valid_salary`, `update_employee`, `delete_employee`) |
| **Vedant Sehgal** | `S26CSEU0258` | Computational analytics engine (`department_summary`, `show_department_summary`, `top_earners`) |
| **Akshay Jain** | `S26CSEU0256` | OOP class hierarchy (`Employee`, `Manager`), Matplotlib visualization (`show_department_chart`), documentation |

---

## Acknowledgements

All records in `employees.csv` are fictional demonstration data created solely for academic coursework under **2026CSAE100 (Computational Thinking and Programming)** at Bennett University.
