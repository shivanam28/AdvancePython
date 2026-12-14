n = int(input("Enter a number: "))

for i in range(1, n+1):
    fact = 1
    for j in range(2, i+1):
        fact *= j
    print(i, "'s factorial: ", fact)