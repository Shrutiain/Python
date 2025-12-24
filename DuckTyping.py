class Add:
    def calculate(self,a,b):
        print("Addition : ",a+b)

class Sub:
    def calculate(self,a,b):
        print("Subtraction : ",a-b)

class Mul:
    def calculate(self,a,b):
        print("Multiplication :",a*b)

class Div:
    pass

def permit(ref,a,b):
    if type(ref).__name__=='Div':
        print("This class does not have required method")
    else:
        ref.calculate(a,b)

def main():
    a=10
    b=30
    permit(Add(),a,b)
    permit(Sub(),a,b)
    permit(Mul(),a,b)
    permit(Div(),a,b)
main()
