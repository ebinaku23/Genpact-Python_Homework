Gradebook CLI - Python 1st Homework Project
#------------------------------------------------------------------------

1. Overview:
This project is a command-line gradebook application written in Python. It allows you to manage students, courses, enrollments, and grades. You can also compute course averages and GPAs.

#------------------------------------------------------------------------

2. Project structure:

gradebook_project/
│
├── gradebook/           # Package containing main code
│   ├── __init__.py
│   ├── models.py        # Student, Course, Enrollment classes
│   ├── storage.py       # JSON persistence
│   └── service.py       # Business logic functions
│
├── scripts/
│   └── seed.py          # Script to populate sample data
│
├── tests/
│   └── test_service.py  # Unit tests
│
├── data/
│   └── gradebook.json   # JSON data file
│
├── logs/
│   └── app.log          # Logging file
│
├── main.py              # CLI entry point using argparse
└── README.md
#------------------------------------------------------------------------

3. Setup

3.1 Clone repo
git clone <repo-url>
cd gradebook_project

3.2 Seed sample data
# option to remove old data
rm data/gradebook.json        
python -m scripts.seed 
Output: 
Seed data added successfully!

3.3 List students
python main.py list students
Output: 
{'id': 1, 'name': 'Erza'}
{'id': 2, 'name': 'Lea'}
{'id': 3, 'name': 'Adea'}

3.4 List courses
python main.py list courses
Output:
{'code': 'MATH101', 'title': 'Calculus'}
{'code': 'CS101', 'title': 'Intro to programming'}

3.5 List enrollments
python main.py list enrollments
Output:
{'student_id': 1, 'course_code': 'MATH101', 'grades': [96]}
{'student_id': 2, 'course_code': 'CS101', 'grades': [82]}
{'student_id': 3, 'course_code': 'CS101', 'grades': [77]}

3.6 Calculate average for a student in a course
python main.py avg --student-id 1 --course MATH101
Output:
Average: 96.0

3.7 Also, calculate GPA for a student
python main.py gpa --student-id 2
Output:
GPA: 82.0

3.8 Add a new student
python main.py add-student --name "Vesa"
Output:
Student added with ID: 4

3.9 Enroll student in a course
python main.py enroll --student-id 4 --course CS101
Output:
Enrollment successful

3.10 Add grade for the student
python main.py add-grade --student-id 4 --course CS101 --grade 88
Output:
Grade added

3.11 Run unit tets (3 tests)
python -m unittest discover -s tests -p "test_service.py"
Output:
...
----------------------------------------------------------------------
Ran 3 tests in 0.013s

OK

#------------------------------------------------------------------------

4. Design Decisions & Limitations

4.1 Persistence: The app saves all data in a JSON file (data/gradebook.json). This keeps things simple and easy to read.
4.2 Validation: The app checks that students have names and grades are between 0 and 100. It won’t accept empty names or invalid grades.
4.3 CLI: All actions are done through the command line using simple commands, like adding a student or listing courses.
4.4 Logging: Important actions and errors are recorded in logs/app.log for reference.
4.5 Limitations:
    `1. There is no login system, meaning anyone can use the app to add or change data.
    2. GPA is calculated as a simple average of grades, and it doesn’t consider credits.
    3. Input checks are really basic also.

