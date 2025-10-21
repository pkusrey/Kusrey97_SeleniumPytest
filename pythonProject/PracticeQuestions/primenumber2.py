# def is_prime(n):
#     if n <= 1:
#         return False
#     for i in range(2, int(n**0.5) + 1):  # check only till sqrt(n)
#         if n % i == 0:
#             return False
#     return True
#
# print("its a prime number" if is_prime(11) else "its not a prime number")


def is_prime(n):
    if n<=1:
        return False
    for i in range(2, int(n**0.5)+1):
        if n %1 ==0:
            return False
    return True

print("its a prime number" , is_prime(11))