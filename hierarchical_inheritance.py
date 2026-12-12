class Details:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def getName(self):
        return self.name

    def getAge(self):
        return self.age


class Employee(Details):
    def __init__(self, name, age, employee_id, department):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.department = department

    def getEmployeeDetails(self):
        print("\n--- Employee Details ---")
        print("Name:", self.getName())
        print("Age:", self.getAge())
        print("Employee ID:", self.employee_id)
        print("Department:", self.department)


class Patient(Details):
    def __init__(self, name, age, patient_id, disease):
        super().__init__(name, age)
        self.patient_id = patient_id
        self.disease = disease

    def getPatientDetails(self):
        print("\n--- Patient Details ---")
        print("Name:", self.getName())
        print("Age:", self.getAge())
        print("Patient ID:", self.patient_id)
        print("Disease:", self.disease)


emp_name = input("Enter Employee Name: ")
emp_age = int(input("Enter Employee Age: "))
emp_id = input("Enter Employee ID: ")
emp_dept = input("Enter Employee Department: ")

pat_name = input("Enter Patient Name: ")
pat_age = int(input("Enter Patient Age: "))
pat_id = input("Enter Patient ID: ")
pat_disease = input("Enter Patient Disease: ")

emp = Employee(emp_name, emp_age, emp_id, emp_dept)
pat = Patient(pat_name, pat_age, pat_id, pat_disease)

emp.getEmployeeDetails()
pat.getPatientDetails()
