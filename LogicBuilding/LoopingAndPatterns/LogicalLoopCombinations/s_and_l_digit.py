n = int(input("Enter a number: "))

small = 9
large = 0
if n == 0: small, large = 0, 0
while n>0:
    digit = n%10
    if digit < small:
        small = digit
    if digit > large:
        large = digit
    # small = min(digit, small)
    # large = max(digit, small)
    n = n//10

print("Smallest: ", small)
print("Largest: ", large)

