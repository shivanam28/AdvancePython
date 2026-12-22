arr = [4,5,8,2,3,6,7]

max_in = 0

for i in range(1, len(arr)):
    if arr[i] > arr[max_idx]:
        max_idx = i
