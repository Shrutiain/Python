#Example 1
'''
class Demo1:
    def disp1(self):
        print("Inside disp1 of Demo1")

class Demo2:
    def disp2(self):
        print("Inside disp2 of Demo2")
        
class Demo3(Demo1, Demo2):
   pass

d3=Demo3()

d3.disp2()
d3.disp1()
'''
#Example 3
"""
class Demo1:
    def disp(self):
        print("Inside disp1 of Demo1")

class Demo2:
    def disp(self):
        print("Inside disp2 of Demo2")
        
class Demo3(Demo2, Demo1):
   pass

d3=Demo3()

d3.disp()
d3.disp()
"""
#Example 3
class Demo1:
    def __init__(self):
      self.x=34
      

class Demo2:
   def __init__(self):
       self.x=19
        
class Demo3(Demo1, Demo2):
   pass

d3=Demo3()
print(d3.x)

















