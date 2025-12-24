#set{}:
#---------------------difference b/w remove() and discard() in set ------
s1={10,20,30,40}
print(s1)#{40, 10, 20, 30}

s1.remove(40)
print(s1)#{10, 20, 30}

#s1.remove(100)
#print(s1)
#Error-if value is not present in the set

s1.discard(20)
print(s1)#{10, 30}

s1.discard(100)#No error if value is not present in the set

#--------------union , intersection and difference between two sets------

c1={1,2,3,4,5}
c2={4,5,6,7}
print(c1.union(c2))
print(c1|c2)


print(c1.intersection(c2))
print(c1&c2)

print(c1-c2)
print(c1.difference(c2))

print(c2-c1)
print(c2.difference(c1))
