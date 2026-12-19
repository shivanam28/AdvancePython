# This approach time complexity is O(n)
def palindrome(s, left=0, right= None):
    if right is None:
        right = len(s) -1
    if left >= right:
        return True
    if s[left] != s[right]:
        return False
    return palindrome(s, left+1, right -1)



# This approach time complexity is O(n)2
# def reverse(str, i=0, rev=""):
#     if i == len(str):
#         return rev
#     return reverse(str, i+1, str[i]+rev)

# def palindrome(str):
#     return reverse(str) == str


str = 'aybcbya'
print(palindrome(str))

