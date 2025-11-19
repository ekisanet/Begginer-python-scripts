# student_marks.py

# Prompt user for five subject marks
marks = []
for i in range(1, 6):
    mark = float(input(f"Enter mark {i}: "))
    marks.append(mark)


total = sum(marks)
average = total / 5

#  grading
if average >= 70:
    grade = "A"
elif average >= 60:
    grade = "B"
elif average >= 50:
    grade = "C"
elif average >= 40:
    grade = "D"
else:
    grade = "E"

#  results
print(f"Total:, {total}")
print("Average:", average)
print("Grade:", grade)
