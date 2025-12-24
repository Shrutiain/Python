#Creation of list:

li1=['Akash','Neha','Priya','Om']
print(li1)
print(type(li1))


li2=[10,20,30,40]
print(li2)



li3=['Akash',30.2,80,8+4j,True,80,80]
print(li3) #['Akash', 30.2, 80, (8+4j), True, 80, 80]

#In list we can store Homogeneous as well as Heterogeneous type of data
# In List we can store duplicate values.
#List is an ordered collection of data
#List is mutable i.e.once we create the list we can modify original list.

#------------------------------------Different operations of list using built-in methods---------------------------------------------------------------
li4=[100,200,300,400]
print(li4) # [100,200,300,400]

# append()-It is used to add one value at a time at the end of the list.append()
# will always accept one argument.

li4.append(400)
print(li4) #[100,200,300,400,400]

# remove()-used to remove first occurrence of value from list.
li4.remove(400)
print(li4) #[100,200,300,400]

# insert(index,value)- You can insert elements at a specific index using the insert() method
li4.insert(1,150)
print(li4) # [10,150,200,300,400]

#pop()- Delete last elements from the list

li4.pop()
print(li4) #[100,150,200,300]

#pop()-With argument pop will remove element from specific index mentioned in arguments
li4.pop(1)
print(li4) #[100,200,300]

#del keyword: Used to delete an element from list using index and del statement.

del li4[1]
print(li4) # [100,300]

# del is used to delete complete list.
del li3
#print(li3) # Error


print('Accessing 0th index value of li4 list:',li4[0])
# Accessing 0th index value of li4 list: 100
print('Accessing 1st index value of li4 list:',li4[1])
# Accessing 1st index value of li4 list: 300


# Concatenating two lists
#1
data1=[10,20,30]
data2=[40,50,60]
merged_data=data1+data2
print("mereged data of data1 list and data2 list:" , merged_data)
# Merged data of data1 list and data2 list:[10,20,30,40,50,60]

#2 extend():
data1.extend(data2)
print(data1) #[10,20,30,40,50,60]





