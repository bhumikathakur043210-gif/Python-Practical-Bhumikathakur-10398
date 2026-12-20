students = []

n = int(input("Enter students: "))

for i in range(n):
    name = input("Name: ")
    marks = tuple(map(int, input("4 marks: ").split()))
    students.append((name, marks))

results = []

for name, marks in students:
    total = sum(marks)
    per = total / 4

    if per >= 90:
        grade = "A"
    elif per >= 80:
        grade = "B"
    elif per >= 70:
        grade = "C"
    elif per >= 60:
        grade = "D"
    else:
        grade = "F"

    print(name, total, per, grade)
    results.append((name, per))

print("Topper:", max(results, key=lambda x: x[1]))
print("Lowest:", min(results, key=lambda x: x[1]))
print("Ranking:", sorted(results, key=lambda x: x[1], reverse=True))