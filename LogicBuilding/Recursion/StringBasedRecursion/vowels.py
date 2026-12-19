def count_vowel(str, i=0, count = 0):
    if i == len(str):
        return count
    
    if str[i] in "aeiouAEIOU":
        count+=1

    return count_vowel(str, i+1, count)

print(count_vowel('Shivani'))


# Another method
# def count_vowel(s, i=0):
#     if i == len(s):
#         return 0

#     is_vowel = 1 if s[i] in "aeiouAEIOU" else 0
#     return is_vowel + count_vowel(s, i + 1)

# print(count_vowel("Shivani"))  # Output: 3