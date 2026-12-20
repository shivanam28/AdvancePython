def atox(str):
    if not str:
        return ""
    char = 'x' if str[0] in 'aA' else str[0]
    return char + atox(str[1:])

str = 'shivani'
print(atox(str))
print(str)