def divisible(arr):
    count = 0
    for i in arr:
        if i%3 == 0 and i%5 == 0:
            count+=1
    return count


arr = [15, 67,34,45]
print(divisible(arr))