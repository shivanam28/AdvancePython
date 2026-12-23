n = int(input("Enter number of integers in the array: "))
arr = []
for i in range(n):
    ele = int(input(f"Enter Integer {i+1}: "))
    arr.append(ele)


print("Array: ")
for i in range(n):
    print(arr[i], end=" ")
    

# Optimized solution 
# n = int(input("Enter n: "))
# arr = [int(input(f"Enter element {i+1}: ")) for i in range(n)]
# print(*arr)
