def difference(arr):
    if not arr:
        return 0
    largest = smallest = arr[0]

    for i in arr:
        if i > largest:
            largest = i
        if i < smallest:
            smallest = i

    return largest - smallest, sum(arr) - (largest+smallest)

arr = [2,3,4,5,6,9]
diff, summ = difference(arr)
print("Difference: ", diff, "\nSum Except largest and Smallest: ", summ)

