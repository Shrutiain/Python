class Student:
    Institute='Kodnest' # static
    def __init__(self,name,marks):
        self.name=name #instance
        self.marks=marks #instance
    def learning(self,grade): #local
        print(self.name,'got',self.marks,'and grade is ',grade)
        result='pass' #local
s1=Student('Akash',33)
print(Student.Institute)
s1.learning('A')
