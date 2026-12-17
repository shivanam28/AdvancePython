def reverse_num(n, rev = 0):
    if n==0:
        return rev

    digit = n%10
    return reverse_num(n//10, rev*10+digit)

n = 5938
print(f"Reverse of {n} is:", reverse_num(n))