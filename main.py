#build-in python module that reads the commands from the terminal and parses arguments example --name or --course
import argparse

#importing the functions so they connect CLI with the logic
from gradebook.service import (
    add_student, add_course, enroll,
    add_grade, list_students, list_courses,
    list_enrollments, compute_average, compute_gpa
)

def main():
    #creating the parser which will be the main controller
    parser = argparse.ArgumentParser(description="Gradebook CLI")

    #the subcommand will let us create many commans like add-student or enroll student 
    subparsers = parser.add_subparsers(dest="command")

    #add student
    p1 = subparsers.add_parser("add-student")
    p1.add_argument("--name", required=True)

    #add course
    p2 = subparsers.add_parser("add-course")
    p2.add_argument("--code", required=True)
    p2.add_argument("--title", required=True)

    #enrolling
    p3 = subparsers.add_parser("enroll")
    p3.add_argument("--student-id", type=int, required=True)
    p3.add_argument("--course", required=True)

    #add grade
    p4 = subparsers.add_parser("add-grade")
    p4.add_argument("--student-id", type=int, required=True)
    p4.add_argument("--course", required=True)
    p4.add_argument("--grade", type=float, required=True)

    #list
    p5 = subparsers.add_parser("list")
    p5.add_argument("type", choices=["students", "courses", "enrollments"])

    #The average
    p6 = subparsers.add_parser("avg")
    p6.add_argument("--student-id", type=int, required=True)
    p6.add_argument("--course", required=True)

    #GPA
    p7 = subparsers.add_parser("gpa")
    p7.add_argument("--student-id", type=int, required=True)

    #this will read the CLI command and refer to the appropriate Python command
    args = parser.parse_args()

    try:
        if args.command == "add-student":
            sid = add_student(args.name)
            print(f"Student added with ID: {sid}")

        elif args.command == "add-course":
            add_course(args.code, args.title)
            print("Course added successfully")

        elif args.command == "enroll":
            enroll(args.student_id, args.course)
            print("Enrollment successful")

        elif args.command == "add-grade":
            add_grade(args.student_id, args.course, args.grade)
            print("Grade added")

        elif args.command == "list":
            if args.type == "students":
                for s in list_students():
                    print(s)

            elif args.type == "courses":
                for c in list_courses():
                    print(c)

            elif args.type == "enrollments":
                for e in list_enrollments():
                    print(e)

        elif args.command == "avg":
            avg = compute_average(args.student_id, args.course)
            print(f"Average: {avg}")

        elif args.command == "gpa":
            gpa = compute_gpa(args.student_id)
            print(f"GPA: {gpa}")

        else:
            parser.print_help()

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()