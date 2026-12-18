def incr(n, curr = 1):
    if curr > n:
        return
    print(curr, end = " ")
    return incr(n, curr+1)

def desc(n):
    if n == 0:
        return
    print(n, end=" ")
    return desc(n-1)

def inc_dec(n):
    if n == 0:
        return
    print(n, end=" ")   # Going down (decreasing)
    inc_dec(n - 1)
    print(n, end=" ")   # Coming back up (increasing)

# incr(5)
# desc(5)
inc_dec(5)

    
    