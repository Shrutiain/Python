# not a true / deep copy
li=[1,2,3,4]
copy_li=li
print(li)
print(copy_li)
li.append(40)
print(li)
print(copy_li)


# true copy/deep copy
# using copy() method

li=[1,2,3,4]
cc_li=li.copy()
print(li)
print(cc_li)
li.append(20)
print(li)
print(cc_li)
