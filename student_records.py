# student_records.py

with open("records.txt", "w") as file:
    for i in range(1, 4):
        name = input(f"Enter name of student {i}: ")
        score = input(f"Enter score of student {i}: ")
        file.write(f"{name} - {score}\n")

print("Student records saved to records.txt")

with open ('records.txt','r') as file:
    content=file.read()
    print(content)


