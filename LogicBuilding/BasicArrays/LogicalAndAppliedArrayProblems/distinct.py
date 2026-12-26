def distinct(arr):
    freq = {}
    distinct = set(arr)

    for i in arr:
        if i in distinct:
            freq[i] = freq.get(i, 0) +1
    unique = []
    for i, val in freq.items():
        if val == 1:
            unique.append(i)
    return freq, unique

arr = [2,4,4,5,2,3]
freq, unique = distinct(arr)
print(freq)
print("Elements that occur exactly once:", unique)