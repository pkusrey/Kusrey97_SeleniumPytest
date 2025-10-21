

def checkPrime(num):
    isPrime = True
    if num<=1:
        isPrime = False
    else:
        for i in range(2,num):
            if num%i==0:
                isPrime = False
                break
    if isPrime:
        print("its is prime number")
    else:
        print("its not a prime")

checkPrime(17)

