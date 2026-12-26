arr1 = [2,3,4,5]
arr2 = [5,6,7,9]

set1 = set(arr1)
set2 = set(arr2)

result = []
for i in set1:
    if i in set2:
        result.append(i)

for i in set2:
    if i in set1:
        result.append(i)

print(result)

# list(set(arr1) ^ set(arr2))