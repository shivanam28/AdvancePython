def print_nums(n, curr = 1):
    if curr > n:
        return
    print(curr, end=" ")
    return print_nums(n, curr+1)

def number_pattern(rows, cols):
    if rows == 0:
        return
    print_nums(cols)
    print()
    return number_pattern(rows-1, cols)

number_pattern(5, 5)