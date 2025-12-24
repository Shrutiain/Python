class Demo1:
    def __init__(self,x):
        self.x=x
    def run(self):
        print("I am runing...!")
class Demo2(Demo1):
    def play(self):
        print("player is playing.....!!")
d2=Demo2(200)
print(d2.x)
d2.play()
d2.run()
