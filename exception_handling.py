def alpha():
   try:
        print("Connection of alpha established")
        a=10
        b=0
        print(a/b)
   except:
        print("Exception Ocurred and Handled : connection of alpha ended")
def beta():
    print("Connection of beta Established")
    alpha()
    print("Connection of beta Ended")
def gamma():
    print("Connection of gamma Established")
    beta()
    print("Connection of gamma ended")

gamma()
