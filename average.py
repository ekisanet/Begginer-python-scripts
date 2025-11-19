def average(numbers):
    return sum(numbers)/len(numbers) if numbers else 0

nums=[12,45,23,78,58]
print("Average:",average(nums))