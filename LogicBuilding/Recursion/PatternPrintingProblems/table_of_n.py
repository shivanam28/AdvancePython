def print_table(n, curr = 1):
    if curr > 10:
        return
    print(f"{n} x {curr} = {n * curr}")
    return print_table(n, curr+1)

print_table(5)