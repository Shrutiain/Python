class Demo1:
    def __init__(self):
        self.y=45

class Demo2(Demo1):
    def __init__(self):
        self.x=90
        super().__init__()
d=Demo2()
print(d.x)
print(d.y)
