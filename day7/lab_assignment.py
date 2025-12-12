# create a class student with attribute name,marks and dictionary of subject:marks
# 1)give method to calculate percentage of students
# 2)have method to print info of a student
# 3)store multiple student in list and find student with max and ,in percentagee

class Students:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

    def calculate_percentage(self):
        total = 0
        for i in self.marks:
            total += self.marks[i]
        return (total / len(self.marks))

    def info(self):
        print("Name:" ,self.name)
        print("Marks:" ,self.marks)
        print("percentage:",self.calculate_percentage())
        return ""




students = [
    Students("ABC", {"AI": 85, "ML": 86, "DA": 82}),
    Students("XYZ", {"AI": 80, "ML": 80, "DA": 70}),
    Students("DEF", {"AI": 90, "ML": 85, "DA": 88})
]

# Print info for all students
print("All Students Info:")
for s in students:
    s.info()
    print("-" * 20)

# Find student with max and min percentage
max_student = max(students, key=lambda s: s.calculate_percentage())
min_student = min(students, key=lambda s: s.calculate_percentage())

print("Student with MAX percentage:")
max_student.info()
print("Student with MIN percentage:")
min_student.info()