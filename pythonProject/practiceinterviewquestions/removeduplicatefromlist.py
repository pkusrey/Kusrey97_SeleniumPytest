import random

import emojis

mylist = [1,2,3,2,3,4,4,5,6]
duplicate = set()
seen = set()

for num in mylist:
    if num in seen:
        duplicate.add(num)
    else:
        seen.add(num)

print(duplicate)
print(seen)



