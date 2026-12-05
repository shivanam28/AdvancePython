# 3. Print all numbers between a and b divisible by 7.

a = int(input("Enter a number: "))
b = int(input("Enter another number: "))

for i in range(a, b+1):
    if i % 7 == 0:
        print(i, end= " ")
    
