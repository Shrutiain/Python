f1=open('demo1.txt','r')
f2=open('demo3.txt','w')
for i in f1.read():
    f2.write(i)

f2.close()
