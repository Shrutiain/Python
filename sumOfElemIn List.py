# write a program to create list of integers and display sum of elements:
length=int(input("Enter length of list"))
original_li2=[]
for i in range(length):
    ele=int(input(f"Enter element at index{i}: "))
    original_li2.append(ele)

sum=0
for i in original_li2:
    sum=sum+i

print("The sum of all elements of Original list is :" , sum)
