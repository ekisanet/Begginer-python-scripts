import math

num = int(input("Enter a number: "))
print(f"The factorial of {num} is: {math.factorial(num)}")

num = int(input("Enter a number: "))
factorial = 1

for i in range(1, num + 1):
    factorial *= i

print(f"The factorial of {num} is: {factorial}")

#recursive case
def factorial(n):
    if n == 1 or n == 0:   # base case
        return 1
    else:
        return n * factorial(n - 1)   # recursive call

