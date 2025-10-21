# list are mutubale and tuples are immutable
mylist = [1,2,3,4]
print(mylist[1])
mylist[2]= 12
mylist.append(123)
print(mylist)
mylist.pop(3)
print(mylist)

mytuple = (1,23,4,5,6)
print(mytuple[2])
# mytuple.append(7)
print(mytuple)