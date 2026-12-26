def avg(arr):
    avg = sum(arr)/len(arr)
    count = 0
    for i in arr:
        if i > avg:
            count+=1
    return count

arr = [2,3,4,5,6]
print("Elements greater than avg:", avg(arr))