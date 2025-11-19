def fibonacci_sequence(n):
    sequence = []
    a, b = 0, 1           # first two Fibonacci numbers
    for _ in range(n):
        sequence.append(a)  # add current number to list
        a, b = b, a + b     # update a and b for next term
    return sequence

# Main program
num_terms = int(input("Enter the number of terms: "))
fib_seq = fibonacci_sequence(num_terms)
print("Fibonacci sequence:", fib_seq)
