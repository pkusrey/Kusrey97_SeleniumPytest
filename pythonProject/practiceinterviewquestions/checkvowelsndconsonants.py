
myinput = "manifest eleven lpa job in pune"
vowels = "aeiouAEIOU"
v_count = 0
c_count = 0

for ch in myinput:
    if ch.isalpha():
        if ch in vowels:
            v_count+=1
        else:
            c_count+=1

print(c_count, ":- consonants count")
print(v_count, ":- vowels count")


