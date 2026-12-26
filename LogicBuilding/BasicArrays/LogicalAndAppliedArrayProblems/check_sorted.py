def check_sorted(arr):
    for i in range(len(arr)-1):
        if arr[i] > arr[i+1]:
            return "Not Sorted in ASC!"
    return "Sorted in ASC order!"


arr = [2,3,4,52,6]
print(check_sorted(arr))
