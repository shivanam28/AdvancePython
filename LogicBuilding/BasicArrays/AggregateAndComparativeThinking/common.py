arr1 = [2,3,4,5]
arr2 = [5,6,7,9,3,10]


if len(arr1) > len(arr2):
        arr1, arr2 = arr2, arr1
        
seen = set(arr1)
common = []
for i in arr2:
    if i in seen: 
        common.append(i)
        seen.remove(i)

print(common)
