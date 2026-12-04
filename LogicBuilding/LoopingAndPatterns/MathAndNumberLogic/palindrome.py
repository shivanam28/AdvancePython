n = int(input("Enter a number: "))
n_rev = 0
n_org = n
while n > 0:
    digit = n % 10
    n_rev = n_rev * 10 + digit
    n //= 10

if n_rev == n_org: 
    print("The number is a palindrome.")
else:
    print("The number is not a palindrome.")