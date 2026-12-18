def line_stars(n):
    if n==0:
        return
    print("*", end="")
    return line_stars(n-1)

def square_stars(row, cols):
    if row==0:
        return
    line_stars(cols)
    print()
    return square_stars(row-1, cols)

square_stars(5, 5)
    