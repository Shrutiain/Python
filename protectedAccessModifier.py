class Test1:
    def __init__(self):
        self._x=10


class Test2(Test1):
    def disp2(self):
        print("Accessing protected variable inside child class(valid)",t1._x)

class Test3:
    def disp3(self):
        print("Accessing protected variable inside non child class(not valid)",t1._x)
        
t1=Test1()
print("Accessing protected variable outside the class (Not valid)",t1._x)
t2=Test2()
t2.disp2()
t3=Test3()
t3.disp3()
