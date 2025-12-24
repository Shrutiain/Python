class GreatGrandParent:
    def cook(self):
        print("GGP is cooking khichdi")

class GrandParent(GreatGrandParent):
    def cook(self):
        print("Grand Parent is cooking Pulao")

class Parent(GrandParent):
    def cook(self):
        print("Parent is cooking Biryani")
       
         
class Child(Parent):
    def cook(self):
        print("child is cooking Magiee")
        super().cook()
        super(Parent,self).cook()
        super(GrandParent,self).cook()

c=Child()
c.cook()

