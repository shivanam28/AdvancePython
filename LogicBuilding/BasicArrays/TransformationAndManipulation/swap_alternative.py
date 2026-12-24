def swap(arr):
    i = 0
    n = len(arr)
    for i in range(0, len(arr) -1, 2):
        arr[i], arr[i+1] = arr[i+1], arr[i]
    return arr


arr = [2,3,4,5,6,7]
print(swap(arr))