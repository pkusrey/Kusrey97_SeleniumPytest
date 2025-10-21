mylist = [1,2,2,3,3,3,4]
mydict  = {}

for i in mylist:
    if i not in mydict:
        mydict[i] =1
    else:
        mydict[i]+=1

print(mydict)

myinput = "i manifest eleven lpa job in pune or gurugram"
mydict2 = {}
for ch in myinput:
    if ch in mydict2:
        mydict2[ch]+=1
    else:
        mydict2[ch] = 1

print(mydict2)