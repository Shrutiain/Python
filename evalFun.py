#eval()
a='10'
a=eval(a)
print(a,type(a))

exp=eval("3+6+0.2")
print(exp,type(exp))

exp=eval("10,20,30")
print(exp,type(exp))

li=list(eval(input()))
even=[i for i in li if i%2==0]
print(even)
