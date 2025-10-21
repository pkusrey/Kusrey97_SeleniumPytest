input = "piyush kusrey"
# rev = ""
# for char in input:
#     rev = char + rev
#
# print(rev)

for word in input.split():
    print(word[::-1], end= " ")