# Student Grade Calculator

def calculate_grade(average):
    if average >= 80:
        return "A"
    elif average >= 60:
        return "B"
    elif average >= 50:
        return "C"
    else:
        return "F"


name = input("Enter student name: ")

subjects = ["Tamil", "English", "Maths", "Science", "Computer"]
marks = []

for subject in subjects:
    mark = int(input("Enter " + subject + " marks: "))
    marks.append(mark)

total = sum(marks)
average = total / len(marks)

print("\n----- STUDENT REPORT -----")
print("Name:", name)
print("Total Marks:", total)
print("Average:", average)
print("Highest Mark:", max(marks))
print("Lowest Mark:", min(marks))

if all(mark >= 50 for mark in marks):
    print("Result: PASS")
    print("Grade:", calculate_grade(average))
else:
    print("Result: FAIL")