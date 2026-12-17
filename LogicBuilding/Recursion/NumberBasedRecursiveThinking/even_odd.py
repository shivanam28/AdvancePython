def even_sum(n):
    if n <= 0:
        return 0
    
    return 2*n + even_sum(n-1)

def odd_sum(n):
    if n <= 0:
        return 0
    
    return n + even_sum(n-1)

print("Sum of first 5 even numbers: ", even_sum(5))
print("Sum of first 5 odd numbers: ", odd_sum(5))

