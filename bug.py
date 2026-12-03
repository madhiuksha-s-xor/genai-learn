employees = [
    {"id": 101, "name": "Arun", "age": 25, "role": "Developer"},
    {"id": 102, "name": "Priya", "age": 24, "role": "Tester"}
]
 
 
def _read_positive_integer(prompt):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Please enter a valid positive integer.")
            continue

        if value > 0:
            return value

        print("Please enter a valid positive integer.")


def _read_required_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value

        print("This field is required.")


def add_employee():
    emp_id = _read_positive_integer("Enter employee ID: ")
    if any(emp["id"] == emp_id for emp in employees):
        print("Employee ID already exists!")
        return

    name = _read_required_text("Enter employee name: ")
    age = _read_positive_integer("Enter employee age: ")
    role = _read_required_text("Enter employee role: ")
 
    employee = {
        "id": emp_id,
        "name": name,
        "age": age,
        "role": role
    }
 
    employees.append(employee)
    print("Employee added successfully!")
 
 
def display_employees():
    for emp in employees:
        print("ID:", emp["id"])
        print("Name:", emp["name"])
        print("Age:", emp["age"])
        print("Role:", emp["role"])
        print("----------------")
 
 
def search_employee():
    emp_id = _read_positive_integer("Enter employee ID to search: ")
 
    for emp in employees:
        if emp["id"] == emp_id:
            print("Employee found:", emp)
            return
 
    print("Employee not found!")
 
 
def delete_employee():
    emp_id = _read_positive_integer("Enter employee ID to delete: ")
 
    for emp in employees:
        if emp["id"] == emp_id:
            employees.remove(emp)
            print("Employee deleted!")
            return
 
    print("Employee not found!")
 
 
def main():
    while True:
        print("\n1. Add Employee")
        print("2. Display Employees")
        print("3. Search Employee")
        print("4. Delete Employee")
        print("5. Exit")
 
        choice = input("Enter your choice: ")
 
        if choice == "1":
            add_employee()
 
        elif choice == "2":
            display_employees()
 
        elif choice == "3":
            search_employee()
 
        elif choice == "4":
            delete_employee()
 
        elif choice == "5":
            print("Exiting application...")
            break
 
        else:
            print("Invalid choice!")
 
 
if __name__ == "__main__":
    main()
