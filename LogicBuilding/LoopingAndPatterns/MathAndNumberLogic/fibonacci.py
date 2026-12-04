# The Fibonacci series (or sequence) is a sequence 
# of numbers where each number is the sum of the 
# two preceding ones, usually starting with 0 and 1.

n = int(input("Enter the number of terms: "))
zero = 0
one = 1
sum = 1

for i in range(n):
    if i <= 1:
        next = i
    else:
        next = zero + one
        zero = one
        one = next 
        sum += next
    print(next, end=" ") 
print(f"\nThe sum of first {n} terms of the Fibonacci series is: {sum}")   

