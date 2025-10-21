
try:
    mylist = [1,2,34,'p']
    rev = []
    for ch in mylist:
        rev = [ch]+rev

    print(rev)
except ArithmeticError as e:
    print("not valid" ,e)

finally:
    print("closing the browser")
