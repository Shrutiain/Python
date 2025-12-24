#WAPP to find maximum number from the list:
length=int(input("Enter length"))
li=[]
for i in range(length):
    ele=int(input("enter elements: "))
    li.append(ele)
max_ele=li[0]
def max_elem(li,max_ele):
    for i in li:
        if i>max_ele:
            max_ele=i
    return max_ele

max_ele=max_elem(li,max_ele)
print("The maximum element is :",max_ele)
