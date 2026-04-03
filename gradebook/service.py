from gradebook.storage import *

#Add student function
def add_student(name:str):
    data = load_data()

    #Generating new ID
    new_id = 1
    if data["students"]:
        new_id = (max(student["id"] for student in data["students"]) + 1)

    student = {"id": new_id, "name": name}
    data["students"].append(student)

    save_data(data)
    return new_id

#####Add course function
def add_course(code, title):
    data = load_data()

    code = code.upper()

    #Prevent duplicates
    if any(course["code"] == code for course in data["courses"]):
        raise ValueError("Course already exists")

    course = {"code": code, "title": title}
    data["courses"].append(course)

    save_data(data)

#####Enroll student in course function
def enroll(student_id, course_code):
    data = load_data()

    #First we have to check if the student exists 
    if not any(student["id"] == student_id for student in data["students"]):
        raise ValueError("Student not found")
    
    #Then we check if the course exists or not
    if not any(course["code"] == course_code.upper() for course in data["courses"]):
        raise ValueError("Course not found")
    
    #Prevent duplicate enrollment
    if any(e["student_id"] == student_id and e["course_code"] == course_code.upper() for e in data["enrollments"]):
        raise ValueError("Student already enrolled in this course")
    

    enrollment = {
        "student_id" : student_id,
        "course_code": course_code.upper(),
        "grades": []
    }

    data["enrollments"].append(enrollment)
    save_data(data)

#####Add grade function
def add_grade(student_id, course_code, grade):
    data = load_data()

    for enrollment in data["enrollments"]:
        if enrollment["student_id"] == student_id and enrollment["course_code"] == course_code.upper():
            if not (0 <= grade <= 100):
                raise ValueError("Grade must be between 0 and 100")
            
            enrollment["grades"].append(grade)
            save_data(data)
            return
    
    raise ValueError("Enrollment not found")

#####Getters 
def list_students():
    data = load_data()
    return data["students"]

def list_courses():
    data = load_data()
    return data["courses"]

def list_enrollments():
    data = load_data()
    return data["enrollments"]


####Compute average grade for a student in a course
def compute_average(student_id, course_code):
    data = load_data()

    for enrollment in data["enrollments"]:
        if enrollment["student_id"] == student_id and enrollment["course_code"] == course_code.upper():
            if not enrollment["grades"]:
                return 0
            return sum(enrollment["grades"]) / len(enrollment["grades"])
        
    raise ValueError("Enrollment not found")

####Compute gpa for a student across all courses
def compute_gpa(student_id):
    data = load_data()
    averages = []

    for enrollment in data["enrollments"]:
        if enrollment["student_id"] == student_id:
            if enrollment["grades"]:
                average = sum(enrollment["grades"]) / len(enrollment["grades"])
                averages.append(average)

    if not averages:
        return 0
    
    return sum(averages) / len(averages)