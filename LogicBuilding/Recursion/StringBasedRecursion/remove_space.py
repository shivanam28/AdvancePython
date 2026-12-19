def remove_space(str, i = 0):
    if i == len(str):
        return ''
    if str[i].isspace():
        return remove_space(str, i+1)
    return str[i] + remove_space(str, i+1)

str = 'shi va n i'
print(remove_space(str))
print(str)