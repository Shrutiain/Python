#eval()

'''
a='10'
a=eval(a)
print(a,type(a))


exp=eval("3+6+0.2")
print(exp,type(exp))

exp2=eval("10,20,30")
print(exp2,type(exp2))

li=list(eval(input()))
even=[i for i in li if i%2==0]
print(even)


'''
#type of variables - static ,local ,instance
"""

class Student:
    Institute='Kodnest' # static variable

    def __init__(self,name,marks):
        self.name=name #instance variable
        self.marks=marks #instance variable

    def learning(self,grade): # local variable
        print(self.name," got ", self.marks ,"and grade is ",grade)
        result="pass" # local variable

s1=Student("Akash ",33)
print(Student.Institute) #static variable can accessed  directly by class
s1.learning("A")
"""

#method overloading
"""
class Demo:
    def disp(self):
        print("Inside disp1 method")
    def disp(self,a):
        print("Inside disp2 method")
    def disp(self,a,b):
        print("Inside disp3 method")

d1=Demo()
#d1.disp()
#d1.disp(10)
d1.disp(10,20)
"""
        





