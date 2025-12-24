class Test1:
    def __init__(self):
        self.__x=10
    def disp1(self):
       print("Accessing private variable inside the same class(valid)",t1.__x)

class Test2(Test1):
    
    def disp2(self):
        print("Accessing private variable inside the child class( not valid)",t1._Test1__x)

class Test3:
    def disp3(self):
        print("Accessing private variable inside the non child class( not valid)",t1._Test1__x)

t1=Test1()
t1.disp1()
print("Accessing private variable outside the  class( not valid)",t1._Test1__x)

t2=Test2()
t2.disp2()

t3=Test3()
t3.disp3()
