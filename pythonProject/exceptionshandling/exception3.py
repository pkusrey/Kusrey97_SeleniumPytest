
try:
    num1 = int(input("enter the number 1 "))
    num2 = int(input("enter the number 2 "))

    result = num1/num2
    print(result)

except FileNotFoundError as e:
    print(e)
except ZeroDivisionError as e:
    print("do not enter zero",e)
except ValueError as e:
    print("please provide correct input", e)

finally:
    print("have a nice day")

