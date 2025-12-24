#file handling
#operation -01 Read Mode:
'''
f1=open('demo1.txt','r')
print(f1.read())

#Write Mode:

f2=open('demo2.txt','w')
f2.write('Learning File handling and writing this content in Demo2 file.')

f2.close()

f3=open('demo1.txt','w')
f3.write('JAVA language')
f3.close()
'''
f3=open('demo1.txt','a')
f3.write(' ')
f3.write(' Java language')
f3.close()


