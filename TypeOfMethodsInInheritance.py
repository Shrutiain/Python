class Parent:
    def cook(self):
        print("Parent is cooking")

    def work(self):
        print("Parent is working")
        
class Child(Parent):  # cook is inherited method
    def work(self): #overriden method 
        print("Child is working")

    def play(self): # specialized method
        print("Child is playing")



c=Child()
c.cook()
c.play()
c.work()
