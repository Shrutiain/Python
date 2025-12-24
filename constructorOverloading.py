class Student:
    def __init__(self):
        print("Inside 0 parameter constructor")
    def __init__(self,a):
        print("Inside 1 parameter constructor")
    def __init__(self,a,b):
        print("Inside 2 parameter constructor")
#s1=Student()
#s1=Student(100)
s1=Student(10,20)
