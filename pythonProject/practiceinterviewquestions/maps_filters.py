mylist = [1,2,4,5]
# for data in range(len(mylist)):
#     mylist[data] = mylist[data]*2
#
# print(mylist)


squared_numbers = map(lambda x:x*2 , mylist)
print(list(squared_numbers))

even_num = list(filter(lambda x: x%2==0, mylist))
print(even_num)


num = [1,3,2,0]
print(sorted(num))
