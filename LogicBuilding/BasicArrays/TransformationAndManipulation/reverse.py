def reverse_array(arr):
    i, j = 0, len(arr)-1

    while(i<j):
        arr[i], arr[j] = arr[j], arr[i]
        # traditional method to swap two values
        # temp = arr[i]
        # arr[i] = arr[j]
        # arr[j] = temp
        i+=1
        j-=1

    return arr

arr = [2,3,4,5,6]
print(reverse_array(arr))