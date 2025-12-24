class Student:
    def __init__(self,name):
        self.name=name
    def study(self):
        print("I am learning...!")
class Course(Student):
    def __init__(self,cname):
        self.cname=cname

class Duration(Student):
    pass

c=Course("Python")
print(c.cname)
c.study()

s=Student("shruti")
print(s.name)
