# A perfect number is a positive integer 
# that is equal to the sum of its proper 
# divisors (all of its positive divisors 
# excluding the number itself).


n = int(input("Enter a number: "))

sum = 0

for i in range(1, n):
    if n%i == 0:
        sum += i

if sum == n:
    print("The number is a perfect number.")            
else:
    print("The number is not a perfect number.")