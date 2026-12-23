def perfect_squares(arr):
    count = 0
    for i in arr:
        sq = int(i**0.5)
        if sq*sq == i:
            count+=1
    return count


arr = [16, 4, 25, 34]
print(perfect_squares(arr))