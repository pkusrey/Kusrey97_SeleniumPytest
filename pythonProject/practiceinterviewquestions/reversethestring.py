myinput = "manifest eleven lpa job in pune"

rev = " ".join(reversed(myinput.split()))
print(rev)


s = "shreya kusrey"
word = s.split()
result = []

for words in word:
    rev = " "
    for ch in words:
        rev = ch+rev

    result.append(rev)

final = " ".join(result)
print(final)
