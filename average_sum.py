y=int(input('how many numbers do you want to enter:'))
numbers=[]
for i in range(1,y+1):
    num=int(input(f"Enter the number {i} :"))
    numbers.append(num)

Sum=sum(numbers)
count=len(numbers)
Average=Sum/count
print(f"Sum of Numbers:{Sum}")
print(f'Average of numbers is : {Average}')

num_above_average=[num for num in numbers if num>Average]
print(f'Numbers above average is :{num_above_average}')