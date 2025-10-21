s  = "piyush kusrey"
words = s.split()
result_words = []

for word in words:
    rev = " "
    for ch in word:
        rev = ch+rev
    result_words.append(rev)


final = " ".join(result_words)
print(final)


s = "shreya kusrey"
# words = s.split()
# result = []
#
# for word in words:
#     rev = " "
#     for ch in word:
#         rev = ch +rev
#     result.append(rev)
#
# final = " ".join(result)
# print(final)