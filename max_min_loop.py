numbers=[]
n=int(input("How many numbers do you want to enter:"))
for i in range(1,n+1):
    num=int(input(f'Enter the number {i} :'))
    numbers.append(num)

print(f'Largest number is :{max(numbers)} \n ')
print(f'Smallest number  is :{min(numbers)}' )
      


