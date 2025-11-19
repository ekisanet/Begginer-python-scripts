integer=int(input('Enter the integer you want to check: '))

if integer>0:
    print(f'The number {integer} is positive.')
elif integer<0:
    print(f'The number {integer} is negative.')
else:
    print(f'The number{integer} is zero.')