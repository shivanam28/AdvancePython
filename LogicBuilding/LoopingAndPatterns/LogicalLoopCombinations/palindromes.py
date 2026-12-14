n = 500

count = 0
for i in range(1, n+1):
    temp = i
    temp_rev = 0

    while temp > 0:
        digit = temp%10
        temp_rev = temp_rev*10 + digit
        temp//=10

    if i == temp_rev:
        print(i, end=", ")
        count+=1

print(f"\nTotal count of palindromes: {count}")
    
        
    