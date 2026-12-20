def print_char(str, i=0):
    if i==len(str):
        return
    print(str[i], end=" ")
    return print_char(str, i+1)

# No index parameter
def print_char2(str):
    if not str:
        return
    print(str[0], end=" ")
    return print_char2(str[1:])

str = 'Shivani'
print_char(str)
print()
print_char2(str)