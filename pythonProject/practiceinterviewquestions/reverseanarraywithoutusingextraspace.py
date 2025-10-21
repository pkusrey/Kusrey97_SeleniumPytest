from practiceinterviewquestions.factorial import factorial

arr = [1,2,3,4,5]
left  = 0
right = len(arr)-1

while left<right:
    arr[left] , arr[right] = arr[right] , arr[left]
    left+=1
    right-=1

print(arr)

print("---------------------------")
# factorial(n) = n*factorial((n-1))
def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n*factorial(n-1)

print("Factorial of given number :-",factorial(5))

print("---------------------------")

# f(0) = 0
# f(1) = 1
# f(2) = f(0)+f(1)
# f(n) = f(n-1) +f(n-2)
# 0 , 1 , 1 , 2 , 3
def fibonacci(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
       return fibonacci(n-1)+fibonacci(n-2)

n=5
for i in range(n):
    print(fibonacci(i))

print("---------------------------")


