#type :01 (No parameter, No return)

def add1():
    a=10
    b=20
    print(a+b)

add1()


#Type : 02 (Parameter, No return)

def add2(a,b):
    print(a+b)
add2(10,20)


#Type: 03 (No parameter, return)
def add3():
    a,b=10,20
    return a+b
result=add3()
print(result)

#Type:04 (parameter,return)

def add4(a,b):
    return(a+b)
print(add4(10,20))
