
# Explicit type casting
a=345.45
print(a,type(a))

#float to int

b=int(a)
print(b,type(b))

#bool to int
#true give 1 and false give 0
c=True
d=int(c)
print(d,type(d))

#int to bool
i=34
x=bool(i)
print(x,type(x))

#complex to int
#not allowed
#print(int(45+9j))


#string to int
print(int('344'))

'''
Not allowed
print(int('True'))
print(int('344.54'))
print(int('False'))
print(int('34+5j'))
'''
