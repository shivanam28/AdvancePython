arr1 = [2,3,4,5]
arr2 = [3,4,5,6,9]


if len(arr1) > len(arr2):
    arr1, arr2 = arr2, arr1

count = 0
seen = set(arr1)

for i in arr2:
    if i in seen:
        count+=1
print(count)