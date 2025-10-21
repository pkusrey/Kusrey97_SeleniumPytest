if 100>10:print("yes")


print("yes") if 100>90 else print("no")


salary = input("enter your salary:- ")
print(type(salary))
sal = int(salary)
print(type(sal))
if sal>40000:
    print("eligible for car loan")
    if sal>60000:
        print("eligible for home loan")
        if sal>100000:
            print("eligible for all types of loans")

else:
    print("sorry we can't serve you loan")