#print number from 1 to n

def print_numbers(n):
    if n == 0:
        return
    
    print_numbers(n-1)
    print(n, end=" ") #just put this line above the function call for (n to 1)

print_numbers(5)