def binary(n):
    if n==0:
        return "0"
    if n==1:
        return "1"
    return str(n%2) + binary(n//2) 

print("32 binary is: ", binary(32))