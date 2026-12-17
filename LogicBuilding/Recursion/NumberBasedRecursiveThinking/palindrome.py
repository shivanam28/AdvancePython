def reverse_num(n, rev=0):
    if n == 0:
        return rev
    digit = n%10
    return reverse_num(n//10, rev*10+digit)

def is_palindrome(n):
    if n < 0:
        return False
    return n==reverse_num(n)

n = 76167
print(n, " is Palindrome:", is_palindrome(n))
