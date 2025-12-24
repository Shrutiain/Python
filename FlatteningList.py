li=[[10,20],[33,60],[87,90,30]]

new_li=[item for sub_li in li for item in sub_li]
print(new_li)


new=[item for subli in li if len(subli)==2 for item in subli]
print(new)

new_list=[item if item%2==0 else "odd" for subli in li for item in subli]
print(new_list)
