s = "iiiii piiiyuushh"
mydict = {}
for i in s:
    if i not in mydict:
        mydict[i]  =1
    else:
        mydict[i] += 1

print(mydict)


arr = [12,3,5,6,7,8]
for num in arr:
    if num%2==0:
        print(num)



str = "pkusrey1@gmail.com"
digit = []
specialchar = []
letter = []
for ch in str:
    if ch.isdigit():
        digit.append(ch)
    elif ch.isalpha():
        letter.append(ch)
    else:
        specialchar.append(ch)

print(digit)
print(specialchar)
print(letter)


