def check_unique(arr):
    if len(arr) == len(set(arr)):
        return 'All elements are unique'
    else:
        return 'Duplicates are present'

arr = [3,4,6,5,7,9]
print(check_unique(arr))

# def all_unique(arr):
#     seen = set()
#     for val in arr:
#         if val in seen:
#             return False
#         seen.add(val)
#     return True  # O(n) time, O(n) space