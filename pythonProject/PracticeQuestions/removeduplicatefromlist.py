list = [1,2,3,42,1,2,3,42]
newlist = []

for i in list:
    if i not in newlist:
        newlist.append(i)

print(newlist)
