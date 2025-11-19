
sentence=input("Enter a sentence : ").strip()

vowels=0
consonant=0
for char in sentence:
    if char.isalpha():
       if char in 'AEIOUaeiou':
           vowels+=1
       else:
           consonant+=1

print(f'Vowels:{vowels},Consonants :{consonant}')


