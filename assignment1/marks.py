students = [
("Alice", [85, 78, 92]),
("Bob", [60, 65, 58]),
("Charlie", [95, 90, 93])
]

#1. Converts the data into a dictionary where student names are keys and marks are stored as tuples.

dict={name:tuple(marks) for name,marks in students}
print(dict)

#2. Calculates the average marks for each student.

average_marks={}
for name,marks in dict.items():
    average_marks[name]=sum(marks)/len(marks)
print(average_marks)

#3. Uses control flow to determine which students passed (average ≥ 75).

passed=[]

for name,avg in average_marks.items():
    if avg>=75:
        passed.append(name)
print(passed)

#4 Creates a list of passed students using a list comprehension.

passed_students=[name for name,avg in average_marks.items() if avg>=75]
print(passed_students)

#5 5. Displays the total number of passed students.
print(len(passed_students))