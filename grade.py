def get_letter_grade(grade):
    if grade >= 90:
        return "A"
    elif grade >= 80:
        return "B"
    elif grade >= 75:
        return "C"
    elif grade >= 60:
        return "D"
    else:
        return "F"

def check_pass_or_fail(grade):
    if grade >= 75:
        return "PASSED"
    else:
        return "FAILED"

def save_student_record(first_name, last_name, grade, letter_grade, status):
    with open('Grade.txt', 'a') as file:
        file.write(f"Name: {first_name} | Last Name: {last_name} | Grade: {grade} | Letter Grade: {letter_grade} | Status: {status}\n")

while True:

    first_name = input("Enter first name: ")
    last_name = input("Enter last name: ")
    grade = int(input("Enter grade: "))

    letter_grade = get_letter_grade(grade)
    status = check_pass_or_fail(grade)

    print("\n----- STUDENT RESULT -----")
    print(f"Name: {first_name} {last_name}")
    print(f"Grade: {grade}")
    print(f"Letter Grade: {letter_grade}")
    print(f"Status: {status}")

    save_student_record(first_name, last_name, grade, letter_grade, status)

    choice = input("\nDo you want to add another student? (yes/no): ").lower()
    if choice != "yes":
        print("All student records have been saved. Goodbye!")
        break
