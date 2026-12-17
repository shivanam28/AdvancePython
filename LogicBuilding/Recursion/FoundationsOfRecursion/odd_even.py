# print only even numbers from 1 to n 

def print_even(n):
    if n == 0:
        return

    print_even(n-1)
    if n%2 == 0:
        print(n, end=" ")

def print_odd(n):
    if n==0:
        return
    print_odd(n-1)
    if n%2 != 0:
        print(n, end=" ")


print("\nEven numbers: ")
print_even(10)
print("\nOdd numbers: ")
print_odd(10)
