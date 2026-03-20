class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    def get_salary(self):
        return self.__salary
    
    def set_salary(self, salary):
        if salary > 0:
            self.__salary = salary
        else:
            print("Enter salary is Invalid.")
    
    def add_bonus(self, percentage):
        if 0 < percentage <=100:
            bonus = self.__salary * (percentage / 100)
            self.__salary += bonus
        else:            
            print("Enter bonus percentage is Invalid.")

    def deduct_tax(self, percentage):
        if 0 < percentage <=100:
            tax = self.__salary * (percentage / 100)
            self.__salary -= tax
        else:            
            print("Enter tax percentage is Invalid.")\
    
    def display(self):
        print(f"Employee Name: {self.name}")
        print(f"Employee Salary: {self.__salary}")

emp1 = Employee("Sanjay R", 50000)
emp1.display()
