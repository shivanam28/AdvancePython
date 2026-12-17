def hcf(a, b):
    if b == 0:
        return a
    return hcf(b, a%b)

print("HCF of 12 and 18 is: ", hcf(12, 18))