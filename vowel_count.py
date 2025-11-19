string=input("Enter a word to check its vowels :").strip()
vowel=0
#def count(string):
for char in string:
    if char.lower()  in "aeiou":
        vowel +=1


print(f'Numbers of vowels : {vowel }')
# anotherr version  with functions
count=0
def count_vowels(s):
    for char in  s.lower():
        if char in "aeiou":
            count +=1
    return count