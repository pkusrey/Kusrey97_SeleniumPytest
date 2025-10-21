input_str = "i am manisfesting 10 lpa job current month 2025"
vowels = "aeiouAEIOU"
count = 0
for char in input_str:
    if char in vowels:
        count+=1

print(count)

dict = {}
for i in input_str:
    if i in dict:
        dict[i]+=1
    else:
        dict[i] = 1

print(dict)

for i in dict:
    print(f"{dict[i]}: {i}")


