def remove(str, char):
    if not str:
        return ''
    ch = '' if str[0].lower() == char.lower() else str[0]
    return ch + remove(str[1:], char)

str = 'Shivani'
print(remove(str, 'i'))

def remove2(s, char, i=0):
    if i == len(s):
        return ''
    ch = '' if s[i] == char else s[i]
    return ch + remove(s, char, i + 1)