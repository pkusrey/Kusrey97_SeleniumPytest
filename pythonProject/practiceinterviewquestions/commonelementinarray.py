arr1 = [1,23,4,5,6]
arr2 = [1,23,4,5,67]
common = []

for num in arr1:
    if num in arr2:
        common.append(num)

print(common)

