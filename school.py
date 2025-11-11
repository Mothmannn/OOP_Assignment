import re
#Part 1: Define the Student class
class Student:
    name = ''
    email = ''
    grades = []

    def __init__(self, name, email, grades):
        self.name = name
        self.email = email
        self.grades = grades

    def add_grade(self, grade):
        self.grades.append(grade)

    def average_grade(self):
        return sum(self.grades) / len(self.grades) if self.grades else 0
    
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")
        print(f"Average Grade: {self.average_grade()}")

    #Part 4: Tuple Practice
    def grades_tuple(self):
        return tuple(self.grades)

# Part 2: Create Student objects, adding grades, and displaying info
student1 = Student("Lucas Rupp", "lucas.rupp@example.com", [88, 92, 100])
student2 = Student("Emma Stone", "emma.stone@example.com", [95, 85, 90])
student3 = Student("John Doe", "john.doe@example.com", [75, 80, 85])

student1.add_grade(90)
student2.add_grade(88)
student3.add_grade(92)

student1.display_info()
student2.display_info()
student3.display_info()

#Part 3: Dictionary and Set Integration
student_dict = {
    student1.email: student1,
    student2.email: student2,
    student3.email: student3
}

def get_student_by_email(email):
    student_email = student_dict.get(email)
    return student_email

grades_set = set()
for student in student_dict.values():
    for grade in student.grades:
        grades_set.add(grade)

print(grades_set)

#Part 4: Tuple Practice (cont.)
try:
    student1.grades_tuple()[1] = 66
except:
    print("Error: Tuples are immutable and cannot be modified.")

#Part 5: List Operations
#Removes the last grade from each student's list
for student in student_dict.values():
    student.grades.pop(-1)
    print("Last grade removed:", [student.grades for student in student_dict.values()])

#Prints the first and last grade of each student
for student in student_dict.values():
    print(student.grades[0], student.grades[-1])

#Prints the number of grades for each student
for student in student_dict.values():
    print(len(student.grades))

#Part 6: Bonus - Regex Practice
#Email validation
for student in student_dict.values():
    if re.match(r"[^@]+@[^@]+\.[^@]+", student.email):
        print(f"Valid email: {student.email}")
    else:
        print(f"Invalid email: {student.email}")

#Count how many grades are above 90 across all students
above_90_count = 0
for student in student_dict.values():
    for grade in student.grades:
        if grade > 90:
            above_90_count += 1
print("Number of grades above 90:", above_90_count)