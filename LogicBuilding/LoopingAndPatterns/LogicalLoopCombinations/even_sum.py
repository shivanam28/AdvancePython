n = 100
for i in range(n):
    temp = i
    d_sum = 0
    while temp > 0:
        d_sum+= temp%10
        temp//=10
    if d_sum%2 == 0:
        print(f"{i} digit's sum is {d_sum} (even)")