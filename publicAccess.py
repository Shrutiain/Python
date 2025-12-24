class Demo:
    def __init__(self,x):
        self.x=x
        
d=Demo(10)
print( d.x)

class Demo1(Demo):
    def disp1(self):
        print( d.x)
        
dm1=Demo1(200)
dm1.disp1()

