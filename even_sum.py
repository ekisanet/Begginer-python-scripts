numbers=[]
y=int(input("How many numbers do you want to enter :"))
even_sum=[]
odd_sum=[]
for i in range (1,y+1):
    num=int(input(f"Enter the number {i} :"))
    numbers.append(num)
    if num % 2==0:
        even_sum.append(num)
    elif num % 2==1:
        odd_sum.append(num)
print(f'Sum of even numbers: {sum(even_sum)}')       
print(f'Sum of odd numbers: {sum(odd_sum)}')s