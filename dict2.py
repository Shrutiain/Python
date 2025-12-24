student_details={
    'Akash':450,
    'Prakash':300,
    'Om':300,
    'Altaf':340,
    'Neha':400
    }

print("Is Om present in dict:",'Om' in student_details)
print("Prabhas is not present in dict:",'Prabhas' not in student_details)

for i in student_details:
    print(i,end=' ')

print()

#items(): Returns tuples holding key:value pairs
for i in student_details.items():
    print(i)


#keys(): will display all the keys
for i in student_details.keys():
    print(i,end=' ')

print()

#value()-will display all the values
for i in student_details.values():
    print(i,end=' ')
