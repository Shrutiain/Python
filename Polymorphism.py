#code with code flexibility and code compactness:
class Calculator:
    def calculate(self,a,b):
        print("calculating result of a and b")
    
class Add(Calculator):
     def calculate(self,a,b):
        print("Additon : ",a+b)
        
class Sub(Calculator):
     def calculate(self,a,b):
        print("Subtraction : ",a-b)

class Mul(Calculator):
     def calculate(self,a,b):
        print("Multiplication : ",a*b)

class Div(Calculator):
     pass

def permit(ref,a,b):
    ref.calculate(a,b)

def main():
    a=20
    b=30
    permit(Add(),a,b)
    permit(Sub(),a,b)
    permit(Mul(),a,b)
    permit(Div(),a,b)
main()


