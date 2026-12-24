def reverse(arr, left, right):
    while(left<right):
        arr[left], arr[right] = arr[right], arr[left]
        left +=1
        right -=1


def rotate_left(arr, shift):
    n = len(arr)
    if n > 1:
        shift = shift%n
        if shift!=0:
            reverse(arr, 0, shift-1)
            reverse(arr, shift, n-1)
            reverse(arr, 0, n-1)

    return arr

def rotate_right(arr, shift):
    n = len(arr)

    if n > 1:
        shift = shift%n
        if shift !=0:
            reverse(arr, 0, n-shift-1)
            reverse(arr, n-shift, n-1)
            reverse(arr, 0, n-1)
    return arr


arr = [2,3,4,5,6]
print(rotate_left(arr, 2))
print(rotate_right(arr, 3))

