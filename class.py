class Employee:
    def _init_(self, name, salary, department, position):
        self.name=name
        self.salary=salary
        self.department=department
        self.position=position
        
    def give_raise(self, amount):
        self.salary+=amount
        
employee1 = Employee("John", 4400, "IT", "DevOps")

print(employee1.salary)

employee1.give_raise(500)

print(employee1.salary)