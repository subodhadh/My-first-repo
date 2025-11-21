class employee:

    total_salary=0

    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
        employee.total_salary+=salary

    @classmethod
    def total(cls):
        return f"The total salary of the employees is {cls.total_salary}"
emp1=employee("Ram",2000)
emp2=employee("Hari",3000)

print(employee.total())