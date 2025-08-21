class Student:
    college_name = "Svvv Indore"
    
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
        print("Adding a new student...")

s1 =Student("Krish",97)
print(s1.name, s1.marks)

s2 =Student("Dhanpal",88)
print(s2.name, s2.marks) 


print(Student.college_name) #class attributes
