def even_odd(arr):
    even, odd = 0,0
    for i in range(len(arr)):
        if arr[i] % 2 == 0:
            even+=arr[i]
        else:
            odd+=arr[i]
    return f"Sum of Even: {even} and Odd: {odd}"

arr = [3,6,2,8,7,3]
print(even_odd(arr))

# def sum_even(arr):
#     return sum(val for val in arr if val % 2 == 0)  # O(n) time, O(1) space

# def sum_odd(arr):
#     return sum(val for val in arr if val % 2 != 0)  # O(n) time, O(1) space