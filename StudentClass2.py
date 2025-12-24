class Student:
    def __init__(self,username,rollNo):
        self.username=username
        self.rollNo=rollNo


    def study(self):
         print(self.username,"is studying")

s1=Student('Akash',24)
s2=Student('Punith',30)
