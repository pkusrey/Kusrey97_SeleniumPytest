mylist = [1,23,43,2]
largest = float("-inf")
secondlargest = float("-inf")

for i in range(0,len(mylist)):
    if mylist[i]>largest:
        secondlargest = largest
        largest = mylist[i]

    elif mylist[i]>secondlargest and mylist[i]!=largest:
        secondlargest = mylist[i]

print(secondlargest)





