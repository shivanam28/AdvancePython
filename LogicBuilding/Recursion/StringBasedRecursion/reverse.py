def print_reverse(s, i=0):
    if i == len(s):
        return
    print_reverse(s, i + 1)
    print(s[i], end="")

print_reverse("Shivani")

# Slicing based
def print_reverse(s):
    if not s:
        return
    print_reverse(s[1:])
    print(s[0], end="")

print_reverse("Shivani")