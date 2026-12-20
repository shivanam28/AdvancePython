def uppercase(str):
    if not str:
        return ''
    return str[0].upper() + uppercase(str[1:])

print(uppercase('shivani'))