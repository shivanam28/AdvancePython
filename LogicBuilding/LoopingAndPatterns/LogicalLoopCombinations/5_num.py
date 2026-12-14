
print("Enter five number's to get their sum: ")
summ = 0

for i in range(5):
    n = int(input(f"Enter number {i + 1}: "))
    if n == 0:
        continue
    
    summ += n
print("Sum: ", summ)