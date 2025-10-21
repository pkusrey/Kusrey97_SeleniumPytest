num = int(input("Enter the number :- "))
fact = 1

if num<=0:
    print("entered value is negative , please enter positive value")

elif num ==0:
    print("fact of 0 is 1")
else:
    for i in range(1, num+1):
        fact = fact*i

    print(f" factorial of {num} is {fact}")



