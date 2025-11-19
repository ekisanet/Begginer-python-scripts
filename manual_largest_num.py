
#manual lmax/min concept
list=[45,89,0,34,12,44,36]

largest=[list[0]]
smallest=[list[0]]

for num in list:
    if num>largest:
        largest=num
    elif num<smallest:

        smallest=num
print(f"Largest :{largest}")
print(f'Smallest :{smallest}')
        