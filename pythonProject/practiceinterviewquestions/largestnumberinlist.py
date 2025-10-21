

arr = [1,23,45,21,90,89]
largest = float("-inf")
secondlargest = float("-inf")

for i in range(len(arr)):
    if arr[i]>largest:
        secondlargest = largest
        largest = arr[i]

    elif arr[i]>secondlargest and arr[i]!=largest:
        secondlargest = arr[i]

print(largest)
print(secondlargest)