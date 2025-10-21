from practiceinterviewquestions.secondlargestelement import secondlargest

# input_list.sort()
# print(input_list)
#
# print(input_list[-2])
# input_list = [1,2,3,4,5,100,90]
# largest = float("-inf")
# secondlargest = float("-inf")
#
# n = len(input_list)
# for i in range(0,n):
#     if input_list[i]>largest:
#         secondlargest = largest
#         largest = input_list[i]
#     elif input_list[i] > secondlargest and input_list[i]!=largest:
#         secondlargest = input_list[i]
#
# print(secondlargest)




input_list = [1,2,34,45,3]
largest = float("-inf")
secondlargest = float("-inf")

n = len(input_list)
for i in range(0 , n):
    if input_list[i]>largest:
        secondlargest = largest
        largest = input_list[i]
    elif input_list[i]> secondlargest and input_list[i]!=largest:
        secondlargest = input_list[i]

print(secondlargest)









