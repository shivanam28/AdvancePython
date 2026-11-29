# 6. Take two numbers and check if both are positive and their sum is less than 100.

a = int(input("Enter number 1: "))
b = int(input("Enter number 2: "))

if a > 0 and b > 0 and (a+b) < 100: 
    print(f"Both number are positive and sum is {a+b}.")
else: 
    print("Both number are not positive and sum < 100.")