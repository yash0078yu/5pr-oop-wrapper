class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name :", self.name)
        print("Age  :", self.age)


class Employee(Person):
    def __init__(self, name, age, emp_id, salary):
        super().__init__(name, age)
        self.__emp_id = emp_id
        self.__salary = salary

    def get_emp_id(self):
        return self.__emp_id

    def set_emp_id(self, emp_id):
        self.__emp_id = emp_id

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if salary > 0:
            self.__salary = salary

    def display(self):
        super().display()
        print("Employee ID :", self.__emp_id)
        print("Salary      :", self.__salary)

    def __del__(self):
        print("Employee object destroyed")


class Manager(Employee):
    def __init__(self, name, age, emp_id, salary, department):
        super().__init__(name, age, emp_id, salary)
        self.department = department

    def display(self):
        super().display()
        print("Department  :", self.department)


class Developer(Employee):
    def __init__(self, name, age, emp_id, salary, language):
        super().__init__(name, age, emp_id, salary)
        self.language = language

    def display(self):
        super().display()
        print("Language    :", self.language)


person_obj = None
employee_obj = None
manager_obj = None
developer_obj = None

while True:
    print("\n--- Employee Management System ---")
    print("1. Create Person")
    print("2. Create Employee")
    print("3. Create Manager")
    print("4. Create Developer")
    print("5. Show Details")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        person_obj = Person(name, age)
        print("Person created")

    elif choice == "2":
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        emp_id = input("Enter employee ID: ")
        salary = float(input("Enter salary: "))
        employee_obj = Employee(name, age, emp_id, salary)
        print("Employee created")

    elif choice == "3":
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        emp_id = input("Enter employee ID: ")
        salary = float(input("Enter salary: "))
        dept = input("Enter department: ")
        manager_obj = Manager(name, age, emp_id, salary, dept)
        print("Manager created")

    elif choice == "4":
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        emp_id = input("Enter employee ID: ")
        salary = float(input("Enter salary: "))
        lang = input("Enter programming language: ")
        developer_obj = Developer(name, age, emp_id, salary, lang)
        print("Developer created")

    elif choice == "5":
        print("\nShow Details")
        print("1. Person")
        print("2. Employee")
        print("3. Manager")
        print("4. Developer")

        show = input("Enter choice: ")

        if show == "1" and person_obj:
            person_obj.display()
        elif show == "2" and employee_obj:
            employee_obj.display()
        elif show == "3" and manager_obj:
            manager_obj.display()
        elif show == "4" and developer_obj:
            developer_obj.display()
        else:
            print("No record found")

    elif choice == "6":
        print("Exiting system...")
        break

    else:
        print("Invalid choice")
