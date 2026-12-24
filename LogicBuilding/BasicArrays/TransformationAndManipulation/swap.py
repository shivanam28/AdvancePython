def swap(arr):
    first = 0
    last = len(arr) -1

    temp = arr[first]
    arr[first] = arr[last]
    arr[last] = temp

    return arr 



arr = [2,3,4,5]
print(swap(arr))

