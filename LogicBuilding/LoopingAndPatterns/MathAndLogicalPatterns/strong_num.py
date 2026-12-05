# 8. Check if a number is a strong number (sum of factorials of digits = number).

n = int(input("Enter a number: "))

n_org = n
sum = 0
while n>0:
    fact = 1 
    num = n % 10
    for i in range(1, num+1):
        fact *= i
    sum += fact 
    n //= 10

if sum == n_org and n_org > 0:
    print(n_org, "is a strong number")  
else:
    print(n_org, "is not a strong number")