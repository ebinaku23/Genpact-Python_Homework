class Student:
    id_counter = 1

    def __init__(self, name: str):
        if not name.strip():
            raise ValueError("Name cannot be empty.")
        self.id = Student.id_counter
        Student.id_counter += 1
        self.name = name

    def __str__(self):
        return f"Student(id = {self.id}, name ='{self.name}')"
    
########################
class Course:
    def __init__(self, code: str, title: str):
        if not code.strip():
            raise ValueError("Course code cannot be empty.")
        if not title.strip():
            raise ValueError("Course title cannot be empty.")
        self.code = code.upper() #ex CS101
        self.title = title

    def __str__(self):
        return f"Course(code = {self.code}, title ='{self.title}')"

########################
class Enrollment:
    def __init__(self, student_id:int, course_code:str):
        self.student_id = student_id
        self.course_code = course_code
        self.grades = [] 

    def add_grade(self, grade:float):
        if grade < 0 and grade > 100:
            raise ValueError("Grade has to be between 0 and 100")
        self.grades.append(grade)

    def compute_average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)
    
    def __str__(self):
        return (f"Enrollment(student_id = '{self.student_id}', course_code = '{self.course_code}',  grades = {self.grades})")