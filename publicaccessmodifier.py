class Demo:
    def __init__(self,x):
        self.x=x
        
d1=Demo(10)
print(d1.x)

class  Demo1(Demo):
    def disp1(self):
        print(d1.x)

d2=Demo1(20)
print(d2.x)
d2.disp1()

class Demo2:
    def disp2(self):
        print(d1.x)
d3=Demo2()
d3.disp2()
