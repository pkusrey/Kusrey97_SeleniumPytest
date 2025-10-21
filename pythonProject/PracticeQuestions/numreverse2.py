num = 234
# rev = 0
# while(num>0):
#     digit = num%10
#     rev = rev*10 +digit
#     num = num//10
#
# print(rev)

num = 2345
rev = 0
while(num>0):
    digit = num%10
    rev = rev*10 + digit
    num = num//10
sum = 0
while(num>0):
    digit = num%10
    sum = sum+digit
    num = num//10

print(sum)
#
# input = "piyush kusrey"
# rev = " "
# for ch in input:
#     rev = ch+rev
#
# print(rev)

# s = "piyush kusrey"
# words = s.split()
# result = []
# for word in words:
#     rev = " "
#     for ch in word:
#         rev = ch+rev
#     result.append(rev)
#
# final_result = " ".join(result)
# print(final_result)
# print(s[::-1])

s = "piyushshshssh"
# mydict = {}
#
# for ch in s:
#     if ch not in mydict:
#         mydict[ch] = 1
#     else:
#         mydict[ch]+=1
#
# print(mydict)
# print(set(s))

seen = set()
duplicate = {}
count = 0
#
# for ch in s:
#     if ch in seen:
#         duplicate[ch] = duplicate.get(ch,0)+1
#     else:
#         seen.add(ch)
#
# print(duplicate)

for ch in s:
    if ch in seen:
        # duplicate[ch] = duplicate.get(ch,0)+1
        if ch not in duplicate:
            duplicate[ch] = 1
        else:
            duplicate[ch]+=1
    else:
        seen.add(ch)

print(duplicate)














