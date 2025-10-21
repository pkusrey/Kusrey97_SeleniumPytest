input = "i am Manifesting that i will get 9 lpa job in bangalore"
dict = {}

for i in input.lower():
    if i not in dict:
        dict[i] = 1
    else:
        dict[i]+=1

# print(dict)


for i in dict:
    print(f"{i} {dict[i]}")