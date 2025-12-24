#Example 1

class Demo1:
    def __init__(self):
        self.x=100

class Demo2(Demo1):
    pass
d2=Demo2()
print(d2.x)
d1=Demo1()
print(d1.x)


#Example 2

class Demo3:
    pass

class Demo4(Demo3):
    def __init__(self):
        self.x=100
d3=Demo3()

d4=Demo4()
print(d4.x)

#Example 3

class Demo5:
    def __init__(self):
        self.x=100
class Demo6(Demo5):
    def __init__(self):
        self.y=200
d5=Demo5()
print(d5.x)
d6=Demo6()
#print(d6.x)
print(d6.y)


#Example 4

class Demo7:
    def __init__(self):
        self.x=100
class Demo8(Demo5):
    def __init__(self):
        self.x=200
d7=Demo7()
print(d7.x)
d8=Demo8()
print(d8.x)
    
