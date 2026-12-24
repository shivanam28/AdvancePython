def copy(arr1):
    arr2 = [i for i in arr1]
    return arr2

arr = [2,3,4,5]
arr_copy = copy(arr)
print(arr_copy)