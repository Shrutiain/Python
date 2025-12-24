'''
# if - else

age=int(input("Enter your age"))
if age>18:
    print("Eligible for Permanent DL")
else:
    print("Eligible for Learning DL")

'''

#if-elif-else

salary=int(input('Enter the salary'))
if salary<35000:
    tax=0.3*salary
    
    
elif salary<45000:
    tax=0.4*salary
   

elif salary<65000:
    tax=0.6*salary

else:
    tax=0.7*salary

print("Tax is",tax,"and Salary is ",salary)
