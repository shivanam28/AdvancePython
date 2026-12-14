n = int(input("Enter a number: "))

sum_odd = 0
sum_even = 0
while n>0:
    digit = n % 10
    if digit % 2==0: 
        sum_even += digit
    else:
        sum_odd += digit
    n = n//10
print("Even digit's sum: ", sum_even)
print("Odd digit's sum: ", sum_odd)