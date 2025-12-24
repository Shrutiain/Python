def add(a,b):
   
    print(a+b)
    
def sub(a,b):
    
    print(a-b)

def mul(a,b):
   
    print(a*b)

def div(a,b):
   
    print(a/b)

#To see the output execute Module1:
if __name__=='__main__':
    add(100,200)
    
#To see the output execute Module2:    
if __name__=='Module1':
    sub(200,50)
