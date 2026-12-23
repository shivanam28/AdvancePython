def search(target ,arr):
    for i in range(len(arr)):
        if arr[i] == target:
            return f"Present at position {i+1}."
        else:
            continue
    print("This element doesn't exist!!")

arr = [2,3,7,6,3,4]
print(search(7, arr))

# def exists(arr, x):
#     return x in arr  # O(n) time, O(1) space