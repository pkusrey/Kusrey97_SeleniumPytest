mylist = [1,2,3,4,5]
left = 0
right = len(mylist) -1

while left<right :
    mylist[left] ,  mylist[right] = mylist[right] ,  mylist[left]
    left+=1
    right-=1

print(mylist)