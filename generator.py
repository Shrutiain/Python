def disp():
    print("one")
    yield 10
    print("Two")
    yield 20
    yield 30
res=disp()
print(next(res)) #Creation of Generator Iterator Object.
print(next(res))
   
print(next(res))
print(next(res))#StopIteration
