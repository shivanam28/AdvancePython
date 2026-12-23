arr = [2,4,7,9,4,64]

min_ele = float('inf')
for i in arr:
    min_ele = min(min_ele, i)
print("Maximum Element in Array: ", min_ele)
