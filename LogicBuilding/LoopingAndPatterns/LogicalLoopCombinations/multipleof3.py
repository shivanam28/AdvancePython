n = 100

for i in range(n):
    temp = i
    d_sum = 0
    while temp>0:
        digit = temp % 10
        d_sum += digit
        temp = temp//10

    if d_sum % 3 == 0:
        print(i, end=", ")
