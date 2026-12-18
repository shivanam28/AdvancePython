def sum_num(n, sum, curr = 1):
    if curr > n:
        print(f" = {sum}")
        return 
    print(f"{curr} + ", end= "")
    sum+=curr
    return sum_num(n, sum, curr+1)

def sum_series(n):
    if n == 1:
        print("1", end= "")
        return 1
    total = sum_series(n-1)
    print(f" + {n}", end="")
    return total +n

sum_num(5, 0)
res = sum_series(5)
print(f" = {res}")