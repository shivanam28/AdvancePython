def print_line(n, ch= 'A'):
    if n==0:
        return
    print(ch, end="")
    return print_line(n-1, chr(ord(ch)+1))

def print_abc(n, curr = 1):
    if curr > n:
        return
    print_line(curr)
    print()
    return print_abc(n, curr+1)

print_abc(5)