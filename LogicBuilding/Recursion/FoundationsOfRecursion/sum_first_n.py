def sum_natural_nums(n):
    if n<=0:
        return 0

    return n + sum_natural_nums(n-1)

print(sum_natural_nums(5))