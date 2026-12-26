def check_sorted(arr):
    for i in range(len(arr)-1):
        if arr[i] < arr[i+1]:
            return "Not Sorted in DESC order!"
    return "Sorted in DESC order!"


arr = [3,2,1, 7]
print(check_sorted(arr))