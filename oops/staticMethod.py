class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
        
    def get_avg(self):
        sum =0
        for val in self.marks:
            sum += val
        print("Hi", self.name,"your avg score is :",sum/3)
        
    @staticmethod   #Decorators
    def college():
        print("Svvv Indore")
            
s1 =Student("Krish",[87,98,99])
s1.get_avg()

#if I change my attribute value 
s1.name = "Yuvraj"
s1.get_avg()
s1.college()