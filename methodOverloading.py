class Demo:
    def disp(self):
        print("Inside disp1 method")
    def disp(self,a):
        print("Inside disp2 method")
    def disp(self,a,b):
        print("Inside disp3 method")
d1=Demo()
#d1.disp()
#d1.disp(100)
d1.disp(100,200)
