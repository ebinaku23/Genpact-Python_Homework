# Gradebook CLI - Python 1st Homework Project

---

## Overview
This project is a command-line gradebook application written in Python. It allows you to manage students, courses, enrollments, and grades. You can also compute course averages and GPAs.

---

## Project Structure
gradebook_project/  
├── gradebook/ # Package containing main code  
│ ├── init.py  
│ ├── models.py # Student, Course, Enrollment classes  
│ ├── storage.py # JSON persistence  
│ └── service.py # Business logic functions  
├── scripts/  
│ └── seed.py # Script to populate sample data  
├── tests/  
│ └── test_service.py # Unit tests  
├── data/  
│ └── gradebook.json # JSON data file  
├── logs/  
│ └── app.log # Logging file  
├── main.py # CLI entry point using argparse  
└── README.md  

---

## Setup

### 1. Clone the repository
bash  
git clone https://github.com/ebinaku23/Genpact-Python_Homework.git  
cd gradebook_projet

### 2. Seed sample data
Optionally remove old data:  
rm data/gradebook.json  
then:  
python -m scripts.seed

Output:  
Seed data added successfully!

### 3. CLI Commands Examples
3.1 List students:  
python main.py list students

Output:  
{'id': 1, 'name': 'Erza'}
{'id': 2, 'name': 'Lea'}
{'id': 3, 'name': 'Adea'}

3.2 List courses:  
python main.py list courses

Output:  
{'code': 'MATH101', 'title': 'Calculus'}
{'code': 'CS101', 'title': 'Intro to programming'}

3.3 List enrollments:  
python main.py list enrollments

Output:  
{'student_id': 1, 'course_code': 'MATH101', 'grades': [96]}
{'student_id': 2, 'course_code': 'CS101', 'grades': [82]}
{'student_id': 3, 'course_code': 'CS101', 'grades': [77]}

3.4 Calculate average for a student in a course:  
python main.py avg --student-id 1 --course MATH101

Output:  
Average: 96.0

3.5 Calculate GPA for a student:  
python main.py gpa --student-id 2

Output:  
GPA: 82.0

3.6 Add a new student:  
python main.py add-student --name "Vesa"

Output:  
Student added with ID: 4

3.7 Enroll a student in a course:  
python main.py enroll --student-id 4 --course CS101

Output:  
Enrollment successful

3.8 Enroll a student in a course:  
python main.py enroll --student-id 4 --course CS101

Output:  
Enrollment successful

3.9 Run unit tests:  
python -m unittest discover -s tests -p "test_service.py"

Output:  
...
Ran 3 tests in 0.013s

OK

---

## Design decisions and limitations
Persistence: All data is stored in a JSON file (data/gradebook.json) for simplicity and readability.  
Validation: Student names cannot be empty, and grades must be between 0-100.  
CLI: All actions are performed via command-line commands.  
Logging: Important actions and errors are logged in logs/app.log.  
Limitations:  
    No login system or authentication, thus anyone can modify the data.  
    GPA is a simple average of grades, not weighted by course credits like in real life.  
    Input validation is basic and may not catch all errors.  
