class employee:
    def __init__(self,fname,lname):
        self.fname=fname
        self.lname=lname
    
    def print_emps(self):
        print(f"The  first name of the employee is {self.fname} and the last name of the employee is {self.lname}")

emp1=employee("Ram","Khadka")
emp1.print_emps()

class manager(employee):
    def __init__(self,fname,lname,prog_language):
        super().__init__(fname,lname)
        self.prog_language=prog_language

    def programming_langauge(self):
        print(f"He learns about {self.prog_language}")
        
        if self.prog_language is "Python":
            print("He is a python developer")
        else:
            print("He learns other language")
    


m1=manager("Hari","Gupta","JAVA")
m1.print_emps()
m1.programming_langauge()
