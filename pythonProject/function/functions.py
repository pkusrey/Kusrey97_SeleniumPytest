def validate_login_button():
    print("login button displayed")

validate_login_button()


def hello_world(a,b):
    sum =a+b
    print(sum)

hello_world(10,30)


def hello_world(c,d=0):
    total =c+d
    return total

newresult = hello_world(10)
print(newresult)