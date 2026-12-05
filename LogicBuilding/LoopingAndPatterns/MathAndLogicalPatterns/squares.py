# 1. Print the squares of numbers from 1 to n.
# 2. Print cubes of numbers from 1 to n.

n = int(input("Enter a number: "))

print("\n \n Squares of numbers from 1 to", n, "are:")
for i in range(1, n+1):
    print(i*i, end= " ")

print("\n \nCubes of numbers from 1 to", n, "are:")
for i in range(1, n+1):
    print(i*i*i, end= " ")

