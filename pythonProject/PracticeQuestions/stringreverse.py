name = "piyush"
# print(name[::-1])
# empty = ""
# rev = empty.join(reversed(name))
# print(rev)
length = len(name)
result = ""
for i in range (length , 0 , -1):
    result += name[i-1]

print(result)


text = "hellow"
reversed_str = ""

for char in text:
    reversed_str = char +reversed_str
print(reversed_str)