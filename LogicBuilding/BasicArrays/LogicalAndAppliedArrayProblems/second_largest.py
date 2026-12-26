def second_largest(arr):
    max1 = float('-inf')
    max2 = float('-inf')

    for i in arr:
        if i > max1:
            max2 = max1
            max1 = i
        elif max1 > i > max2:
            max2 = i
        
    return max2


arr = [3,4,7,8,4,2]
print(second_largest(arr))