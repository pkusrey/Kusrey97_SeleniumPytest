input = "piyuushkusrey"
dict = {}
for i in input:
    if i not in dict:
        dict[i]=1
    else:
        dict[i]+=1

print(dict)