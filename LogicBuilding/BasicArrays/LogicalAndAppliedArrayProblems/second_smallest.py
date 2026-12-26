def second_smallest(arr):
    min1 = float('inf')
    min2 = float('inf')

    for i in arr:
        if i < min1:
            min2 = min1
            min1 = i
        elif min1 < i < min2:
            min2 = i

    return min2

arr = [2,3,4,5]
print(second_smallest(arr))