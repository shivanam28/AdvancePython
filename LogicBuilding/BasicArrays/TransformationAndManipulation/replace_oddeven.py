def replace_even_odd(arr):
    arr = [1 if i%2==0 else 0 for i in arr]
    return arr

arr = [2,3,4,5,6]
print(replace_even_odd(arr))