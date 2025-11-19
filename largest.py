# Input 5 numbers
numbers = []
for i in range(1, 6):
    num = int(input(f"Enter number {i}: "))
    numbers.append(num)

# Initialize largest and smallest with the first number
largest = numbers[0]
smallest = numbers[0]

# Iterate through the list
for num in numbers:
    if num > largest:
        largest = num
    if num < smallest:
        smallest = num

print(f"Largest number: {largest}")
print(f"Smallest number: {smallest}")

numbers = []
for i in range(1, 6):
    num = int(input(f"Enter number {i}: "))
    numbers.append(num)

print(f"Largest number: {max(numbers)}")
print(f"Smallest number: {min(numbers)}")
