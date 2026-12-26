def k_sum(arr, k):
    count = 0
    for i in range(len(arr)):
        for j in range(i+1, len(arr)):
            if arr[i] + arr[j] == k:
                count +=1
    return count

arr = [2,3,4,5]
print("Pairs Count: ", k_sum(arr, 5))


# O(n) time complexity
# freq = {}
# for num in arr:
#     needed = k - num
#     if needed in freq:
#         count += freq[needed]
#     freq[num] = freq.get(num, 0) + 1