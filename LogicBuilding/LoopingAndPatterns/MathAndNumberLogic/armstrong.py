# If a number has n digits, 
# you raise each digit to the n-th power 
# and add them together. If the result equals 
# the original number, it is an Armstrong number.


n = int(input("Enter a number: "))

n_org = n
n_len = len(str(n))
sum = 0

for i in range(n):
    digit = n%10
    sum += digit ** n_len
    n //= 10

if sum == n_org:
    print("The number is an Armstrong number.")
else:
    print("The number is not an Armstrong number.")
