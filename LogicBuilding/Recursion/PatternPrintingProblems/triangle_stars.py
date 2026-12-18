def line_stars(n):
    if n == 0:
        return
    print("*", end="")
    return line_stars(n-1)

def triangle_stars_down(n):
    if n==0:
        return
    line_stars(n)
    print()
    return triangle_stars_down(n-1)


def triangle_stars_up(n, current_n = 1):
    if current_n > n:
        return
    line_stars(current_n)
    print()
    return triangle_stars_up(n, current_n+1)

triangle_stars_down(5)
triangle_stars_up(5)