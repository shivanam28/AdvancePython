def rev_string(str, rev = '', i = 0):
    if i == len(str):
        return rev
    
    return rev_string(str, str[i]+rev, i+1)    

print(rev_string('Shivani'))


# str = "Shivani"
# rev = ''

# for ch in str:
#     rev = ch + rev
# print(rev)
# print(str[::-1])