def cons_vowel_count(s, count_vowel=0, count_const=0):
    if not s:
        return count_vowel, count_const
    if s[0] in 'aeiouAEIOU':
         return cons_vowel_count(s[1:], count_vowel+1, count_const)
    elif s[0].isalpha():
        return cons_vowel_count(s[1:], count_vowel, count_const+1)
    return cons_vowel_count(s[1:], count_vowel, count_const)

s = 'Shivani 123'
vowel, const = cons_vowel_count(s)
print(f"String: {s}\nVowels: {vowel}, Consonants: {const}")