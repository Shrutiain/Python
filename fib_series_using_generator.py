def fib_series():
    a,b=0,1
    while True:
        yield a
        a,b=b,b+1

fib_generator=fib_series()
'''
print(next(fib_generator))
print(next(fib_generator))
print(next(fib_generator))
print(next(fib_generator))
print(next(fib_generator))
print(next(fib_generator))
'''
for i in range(6):
    print(next(fib_generator))
