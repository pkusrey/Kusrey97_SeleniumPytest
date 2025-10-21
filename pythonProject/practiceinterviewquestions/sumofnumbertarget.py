numbers = [1,2,3,4,5]
pairs = []
target = 3
seen = set()

# for i in range(len(numbers)):
#     for j in range(i+1, len(numbers)):
#         if numbers[i]+numbers[j]==target:
#             pairs.append((numbers[i], numbers[j]))
#
# print(pairs)


for num in numbers:
    diff = target - num
    if diff in seen:
        pairs.append((diff , num))

    sub1 = num-target
    if sub1 in seen:
        pairs.append((num , sub1))

    sub2 = target + num
    if sub2 in seen:
        pairs.append((sub2 , num))

    seen.add(num)

print(pairs)