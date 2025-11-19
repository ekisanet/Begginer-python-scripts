fruits = {'melon', 'mango', 'apples', 'cherry'}  # Fixed typo
for fruit in fruits:
    print(fruit)

numbers = set([2, 4, 5, 6, 7, 8, 9, 0])

numbers.add(34)  # Add 34 to the set
print(numbers)   # Print the set after adding 34

# Iterate over the numbers set and print them
for number in numbers:
    print(number, end=" ")
