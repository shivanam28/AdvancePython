def firstOccurance(target, arr):
    for i in range(len(arr)):
        if arr[i] == target:
            return f"First occur at position {i+1}."

# def first_occurrence(arr, x):
#     for i, val in enumerate(arr):
#         if val == x:
#             return i
#     return -1  # O(n) time, O(1) space
        
def lastOccurance(target, arr):
    for i in range(len(arr)-1, 0, -1):
        if arr[i] == target:
            return f"Last occur at position {i+1}."

# def last_occurrence(arr, x):
#     for i in range(len(arr) - 1, -1, -1):
#         if arr[i] == x:
#             return i
#     return -1  # O(n) time, O(1) space
            


arr = [4,3,6,2,4,8,3,4]
print(firstOccurance(3, arr))
print(lastOccurance(3, arr))