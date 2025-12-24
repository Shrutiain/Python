class GreatGrandParent:
    def cook(self):
        print("GGP is cooking khichdi")

class GrandParent(GreatGrandParent):
    def cook(self):
        print("Grand Parent is cooking Pulao")
        super().cook()

class Parent(GrandParent):
    def cook(self):
        print("Parent is cooking Biryani")
        super().cook()
         
class Child(Parent):
    def cook(self):
        print("child is cooking Magiee")
        super().cook()

c=Child()
c.cook()

