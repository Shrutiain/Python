
#Example 1
'''
class UnderAge(Exception):
    pass
def drivingLP():
    age=int(input("Enter Age : "))
    if age<18:
        raise UnderAge
    else:
        print("Go to registration link")
drivingLP()
print("Further Statements")
'''

# Example 2

class InvalidPinError(Exception):
    pass
def validatePin():
    pin=int(input("Enter your Phone Pin: "))
    if pin==8989:
        print("Phone Unlocked ....")
    else:
        raise InvalidPinError
try:
    validatePin()
except:
    print("Two attempts are remaining....")
    try:
        validatePin()
    except:
        print("One attempt is remaining....")
        try:
            validatePin()
        except:
            print("Account blocked....")
