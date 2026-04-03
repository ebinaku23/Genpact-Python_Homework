import unittest
import os
import json

from gradebook.service import add_student, add_course, enroll, add_grade, compute_average


DATA_FILE = os.path.join("data", "gradebook.json")


class TestService(unittest.TestCase):

    def setUp(self):
        #we reset the data before each test
        with open(DATA_FILE, "w") as f:
            json.dump({
                "students": [],
                "courses": [],
                "enrollments": []
            }, f)

    #test add students - basic function
    def test_add_student(self):
        student_id = add_student("Erza")
        self.assertEqual(student_id, 1)

    #test the full workflow
    def test_add_grade_and_average(self):
        sid = add_student("Erza")
        add_course("CS101", "Intro")
        enroll(sid, "CS101")
        add_grade(sid, "CS101", 100)

        avg = compute_average(sid, "CS101")
        self.assertEqual(avg, 100)

    #test an edge case, see how it is handled for example if the student has no grades
    def test_average_no_grades(self):
        sid = add_student("Erza")
        add_course("CS101", "Intro")
        enroll(sid, "CS101")

        avg = compute_average(sid, "CS101")
        self.assertEqual(avg, 0)


if __name__ == "__main__":
    unittest.main()