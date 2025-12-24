class Demo1:
    def __init__(self):
        self.x=100
        super().__init__()
class Demo2:
    def __init__(self):
        self.y=800
       
class Demo3(Demo1,Demo2):
    def __init__(self):
        self.z=500
        super().__init__()

d3=Demo3()
print(d3.z)
print(d3.y)
print(d3.x)
