# factorial(n)  = n*factorial(n-1)
# factorial(0) = 1


def factorial(n):
    if(n==0 or n==1) :
        return 1
    else:
        return n*factorial(n-1)

print(factorial(5))


# f(0) = 0
# f(1) = 1
# f(2) = f(0)+f(1)
# f(n) = f(n-1) + f(n-2)
def fibonacci(n):
    if n==0 :
        return 0
    elif n ==1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)

for i in range(0,8):
    print(fibonacci(i))
