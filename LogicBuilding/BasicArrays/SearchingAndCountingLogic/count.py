def count(target, arr):
    count = 0
    for i in range(len(arr)):
        if arr[i] == target:
            count+=1
    return count

arr = [3,4,7,5,8,5,3]
print(count(3, arr))

# def count_element(arr, x):
#     return arr.count(x)  # O(n) time, O(1) space