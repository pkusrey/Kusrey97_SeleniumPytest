list = [1,2,0,4,0,0,9]



# for i in list:
#     if i==0:
#         list.remove(i)
#         list.append(i)
#
# print(list)
zeros = []
non_zeros = []
for i in list:
    if i==0:
        zeros.append(i)
    else:
        non_zeros.append(i)

    output = non_zeros + zeros
print(output)
