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
-outputs this: Seed data added successfully!

3.3 List students
python main.py list students

3.4 List courses
python main.py list courses

3.5 List enrollments
python main.py list enrollments

3.6 Calculate average for a student in a course
python main.py avg --student-id 1 --course MATH101

3.7 Also, calculate GPA for a student
python main.py gpa --student-id 2

3.8 Add a new student
python main.py add-student --name "Vesa"

3.9 Enroll student in a course
python main.py enroll --student-id 4 --course CS101

3.10 Add grade for the student
python main.py add-grade --student-id 4 --course CS101 --grade 88

3.11 Run unit tets (3 tests)
python -m unittest discover -s tests -p "test_service.py"

#------------------------------------------------------------------------

4. Design Decisions & Limitations

4.1 Persistence: JSON file storage (data/gradebook.json) is used for simplicity.
4.2 Validation: Students must have non-empty names; grades must be 0-100.
4.3 CLI: Built using argparse with subcommands for all operations.
4.4 Logging: Important events and errors are logged to logs/app.log.
4.5 Limitations:
