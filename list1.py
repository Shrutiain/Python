length=int(input("Enter length of list"))
orig_li=[]

for i in range(length):
    ele=int(input("Enter element"))
    orig_li.append(ele)

even_li=[]
for i in orig_li:
    if i%2==0:
        even_li.append(i)

print("Original list",orig_li)
print("Even list",even_li)
