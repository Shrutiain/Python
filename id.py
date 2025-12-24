#comparision of strings
s1='kod'
s2='kod'
if id(s1)==id(s2):
    print("ids are same")
else:
    print("ids are not same")

if s1==s2:
    print("Values are same")
else:
    print("values are not same")

#case2
s1='kod'
s2=s1.lower()
if id(s1)==id(s2):
    print("ids are same")
else:
    print("ids are not same")

if s1==s2:
    print("Values are same")
else:
    print("values are not same")
