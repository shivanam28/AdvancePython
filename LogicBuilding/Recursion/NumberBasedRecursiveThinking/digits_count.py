def count_digits(n):
    if n == 0:
        return 0

    return 1 + count_digits(n//10)

n = 5938
print(f"Count of {n} is:", count_digits(n))

