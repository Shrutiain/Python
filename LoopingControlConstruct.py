'''
#in operator
s1="Kodnest"
if 's' in s1:
    print('Yes Presenet')


str=(input("Enter a string")).lower()
for i in str:
    print(i)


for s in "SHweta":
    print(s)
'''

str=(input('Enter the string')).lower()
for char in str:
    if char in 'aeiou':
        print(char)
        
str=(input('Enter the string')).lower()
for char in str:
    if char in 'aeiou':
        print("Yes , Vowel is present")
        break
