from gradebook.service import add_student, add_course, enroll, add_grade

#adding students
students = ["Erza", "Lea", "Adea"]
student_ids = [add_student(name) for name in students]

#courses
courses = [("MATH101", "Calculus"), ("CS101", "Intro to programming")]
for code, title in courses:
    add_course(code, title)

#ernrolling students in courses
enroll(student_ids[0], "MATH101")  
enroll(student_ids[1], "CS101")    
enroll(student_ids[2], "CS101")

#adding grades
add_grade(student_ids[0], "MATH101", 96)
add_grade(student_ids[1], "CS101", 82)
add_grade(student_ids[2], "CS101", 77)

print("Seed data added successfully!")