class student:



    def __init__(self,name,marks1,marks2,marks3):
        self.name=name
        self.marks1=marks1
        self.marks2=marks2
        self.marks3=marks3
        self.total_marks=marks1+marks2+marks3
    
    def total(self):
        print(f"The total marks of the student {self.name} is {self.total_marks}")
    
    def average(self):
         return f"the average marks of {self.name} is {self.total_marks/3}"
    
student1=student("Ram",20,30,40)
student2=student("Hari",30,40,50)
student3=student("shyam",20,60,70)

print(student1.total())
print(student1.average()) 
print(student2.total())
print(student2.average())
print(student3.total())
print(student3.average())  



    
