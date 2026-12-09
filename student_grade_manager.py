
# ==========================================
# PROJECT: STUDENTS GRADE MANAGER
# ==========================================

# Function to calculate student grade
def calculate_grade(marks):

    if marks >= 90 and marks <= 100:
        return "A"

    elif marks >= 80 and marks < 90:
        return "B"

    elif marks >= 70 and marks < 80:
        return "C"

    elif marks >= 60 and marks < 70:
        return "D"

    else:
        return "F"


# Main program
try:

    print("=" * 45)
    print("       STUDENTS GRADE MANAGER")
    print("=" * 45)

    # Accept number of students
    total_students = int(input("Enter number of students: "))

    if total_students <= 0:
        print("Please enter a number greater than zero.")

    else:

        # Create an empty list
        students = []

        # Collect student information
        for i in range(total_students):

            print(f"\nEnter details of Student {i + 1}")

            name = input("Enter student name: ").strip()

            if not name:
                raise ValueError("Student name cannot be empty.")

            marks = float(input("Enter student marks (0-100): "))

            # Validate marks
            if marks < 0 or marks > 100:
                raise ValueError("Marks must be between 0 and 100.")

            # Calculate grade
            grade = calculate_grade(marks)

            # Store student record
            student = {
                "name": name,
                "marks": marks,
                "grade": grade
            }

            students.append(student)

        # Display final report
        print("\n" + "=" * 55)
        print("              STUDENT GRADE REPORT")
        print("=" * 55)

        print(f"{'Name':<20}{'Marks':<15}{'Grade':<10}")
        print("-" * 55)

        for student in students:

            print(
                f"{student['name']:<20}"
                f"{student['marks']:<15.2f}"
                f"{student['grade']:<10}"
            )

        print("=" * 55)
        print("       STUDENT REPORT GENERATED SUCCESSFULLY!")
        print("=" * 55)


except Exception as e:

    print("\nAn error occurred:", e)

    print("Please restart the program and enter valid details.")
