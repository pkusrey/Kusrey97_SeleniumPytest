input_list = [1,2,[3,4,5]]
l = []

# for newlist in input_list:
#     if isinstance(newlist , list):
#         for emptylist in newlist:
#             l.append(emptylist)
#     else:
#         l.append(newlist)
#
# print(l)

for i in input_list:
    if isinstance(i ,list):
        for j in i:
            l.append(j)
    else:
        l.append(i)
print(l)