def fib_series(n):
    a,b=0,1
    for i in range(n):
        print(a)
        a,b=b,a+b
fib_series(int(input("Enter a number")))
