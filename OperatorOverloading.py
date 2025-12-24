class Demo:
    def __init__(self,x):
        self.x=x
    def __add__(self,other):
        return self.x+other.x
d1=Demo(10)
d2=Demo(20)
print(d1+d2)


#+ operator will invoke __add__()

class Demo1:
    def __init__(self,y):
        self.y=y
    def __sub__(self,other):
        return self.y-other.y
d1=Demo1(100)
d2=Demo1(200)
print(d2-d1)
