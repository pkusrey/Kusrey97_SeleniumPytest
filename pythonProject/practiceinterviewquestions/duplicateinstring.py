s = "programming"
duplicate = {}

for ch in s:
    if ch in duplicate:
        duplicate[ch] +=1
    else:
        duplicate[ch] =1

print(duplicate)

for k ,v in duplicate.items():
    if v>1:
        print(k)