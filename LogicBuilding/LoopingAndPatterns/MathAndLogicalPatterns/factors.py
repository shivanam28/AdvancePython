# 6. Print all factors of a given number.
# 7. Find the sum of all factors of a number.

n = int(input("Enter a number: "))

sum = 0
print("Factors of", n, "are:")
for i in range(1, n + 1):
    if n % i == 0:
        sum+=i
        print(i, end= " ")
print("\nSum of factors of", n, "is:", sum)

