def print_nums(n, curr = 1):
    if curr > n:
        return
    print(curr, end=" ")
    return print_nums(n, curr+1)

def rev_triangle(n):
    if n == 0:
        return
    print_nums(n)
    print()
    rev_triangle(n-1)

rev_triangle(5)