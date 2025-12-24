#WAPP to check whether a number is even or odd

'''
n=int(input("Enter a number"))
if n%2==0:
    print("Number is even")
else:
    print("Number is odd")

'''

# WAPP to check whether a number is positive , negative or zero

'''
n=int(input("Enter a number"))
if n>0:
    print('Number is positive')
elif n<0:
    print('Number is negative')

else:
    print('Number is zero')
'''

#WAPP to check number is between 1-10
'''
n=int(input("Enter a number"))
if n in range(1,10):
    print("Number is in between 1 to 10")
else:
    print("number is out of range")
'''


#Calculator program

n1=int(input("Enter first number"))
n2=int(input("Enter second number"))
choice=int(input("Enter 1 for addition , 2 for subtraction, 3 for multiplication and 4 for division"))


def add(n1,n2):
    print(n1+n2)
def sub(n1,n2):
    print(n1-n2)
def mul(n1,n2):
    print(n1*n2)
def div(n1,n2):
    print(n1/n2)
    
if choice==1:
    add(n1,n2)
elif choice==2:
    sub(n1,n2)
elif choice==3:
    mul(n1,n2)
elif choice==4:
    div(n1,n2)   
else:
    print("Invalid choice")







