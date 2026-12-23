def prime(arr):
    prime = 0
    for num in arr:
        if num <2:
            continue
        is_prime = True
        for j in range(2, int(num ** 0.5) +1):
            if num % j == 0:
                is_prime = False
                break
        if is_prime:
            prime+=num
    return f"Sum of Prime Numbers: {prime}"

arr = [2,3,4,5]
print(prime(arr))