n = int(input("Enter a number: "))

for i in range(n):
    count = 0 # 1's count
    binary = ""
    temp = i
    while temp > 0:
        remainder = temp % 2
        if remainder == 1: count +=1
        binary = str(remainder) + binary
        temp = temp //2

    
    if count % 2 == 0: 
        print(i, "'s Binary term with even one's: ", binary, count)

