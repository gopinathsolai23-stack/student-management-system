from student import Student
import student_service


def get_valid_roll_no(prompt):
    while True:
        roll_no = input(prompt)
        if (
            len(roll_no) == 7
            and roll_no[:4].isdigit()
            and roll_no[4].isalpha()
            and roll_no[5:].isdigit()
        ):
            return roll_no
        else:
            print("Please enter a valid roll number (e.g., 2023C10).")


def display_student(student):
    print(f"ROLL NO : {student[0]}")
    print(f"NAME : {student[1]}")
    print(f"DEPARTMENT : {student[2]}")
    print(f"AGE : {student[3]}")
    print(f"EMAIL : {student[4]}")
    print(f"PHONE NO : {student[5]}")


DEPARTMENTS = ("BCOM", "BSC", "BA", "MCOM", "MA", "MSC")

# MENU USER INTERFACE


def start_menu():
    while True:
        print("=" * 50)
        print("  " * 5, "STUDENT MANAGEMENT SYSTEM", " " * 5)
        print("=" * 50)
        print('"HELLO" CHOOSE THE ACTION FROM BELOW')
        print("INPUT THE NUMBER OF THE ACTION")
        print("1.SEARCH STUDENT DETAILS")
        print("2.ADD STUDENT DETAILS")
        print("3.UPDATE STUDENT DETAILS ")
        print("4.DELETE STUDENT DETAILS")
        print("5.LIST OF ALL STUDENTS")
        print("6.EXIT")

        while True:
            try:
                user_input = int(input("CHOOSE ="))
                break
            except ValueError:
                print("Please choose using a number.")

        # 1.SEARCH STUDENT DETAILS

        if user_input == 1:
            print("SEARCH STUDENT")
            roll_no = get_valid_roll_no("ENTER ROLL NO : ")
            student = student_service.search_student(roll_no)
            if student is None:
                print("STUDENT NOT FOUND")
            else:
                display_student(student)

        # 2.ADD STUDENT DETAILS

        elif user_input == 2:

            print("FILL THE DETAILS OF THE STUDENT")
            roll_no = get_valid_roll_no("ENTER ROLL NO : ")

            while True:
                name = input("NAME : ")

                if name.strip() and name.replace(" ", "").isalpha():
                    break
                else:
                    print("Please enter a valid Name")
            print(f"Available Departments: {DEPARTMENTS}")
            while True:
                department = input("DEPARTMENT : ").upper()
                if department in DEPARTMENTS:
                    break
                else:
                    print("Please select a valid department from the list.")
            while True:
                try:
                    age = int(input("AGE : "))
                    if 1 <= age <= 100:
                        break
                    else:
                        print("Please enter an age between 1 and 100.")
                except ValueError:
                    print("Please enter age using number.")
            while True:
                email = input("EMAIL ID : ")
                if (
                    "@" in email
                    and "." in email
                    and not email.startswith("@")
                    and not email.endswith("@")
                    and not email.startswith(".")
                    and not email.endswith(".")
                ):
                    break
                else:
                    print(
                        "Please enter a valid email address (e.g., gopinath23@gmail.com)."
                    )
            while True:
                phone = input("PHONE NO : ")
                if phone.isdigit() and len(phone) == 10:
                    break
                else:
                    print("Please enter a valid 10-digit phone number.")

            print("ADDING STUDENT")
            student = Student(roll_no, name, department, age, email, phone)
            if student_service.add_student(student):
                print("STUDENT DETAILS ADDED SUCCESSFULLY")

        # 3.UPDATE STUDENT DETAILS

        elif user_input == 3:
            print("STUDENT UPDATE")
            roll_no = get_valid_roll_no("ENTER ROLL NO : ")
            student = student_service.search_student(roll_no)

            if student is None:
                print("STUDENT NOT FOUND")
            else:
                display_student(student)

                print("SELECT WHICH DETAIL TO BE UPDATED")
                print(" 1.ROLL NO ")
                print(" 2.NAME ")
                print(" 3.DEPARTMENT ")
                print(" 4.AGE ")
                print(" 5.EMAIL ")
                print(" 6.PHONE NO ")

                while True:
                    try:
                        update_input = int(input("SELECT NO = "))
                        break
                    except ValueError:
                        print("Please choose using a number.")

                success = False
                no_changes = False
                if update_input == 1:
                    while True:
                        new_value = input("ENTER NEW ROLL NO : ")
                        if new_value == student[0]:
                            no_changes = True
                            break
                        elif (
                            len(new_value) == 7
                            and new_value[:4].isdigit()
                            and new_value[4].isalpha()
                            and new_value[5:].isdigit()
                        ):
                            success = student_service.update_student(
                                roll_no, "roll_no", new_value
                            )
                            break
                        else:
                            print("Please enter a valid roll number (e.g., 23CS001).")

                elif update_input == 2:
                    while True:
                        new_value = input("ENTER NEW NAME : ")
                        if new_value == student[1]:
                            no_changes = True
                            break
                        elif new_value.strip() and new_value.replace(" ", "").isalpha():
                            success = student_service.update_student(
                                roll_no, "name", new_value
                            )
                            break
                        else:
                            print("Please enter a valid Name")

                elif update_input == 3:
                    print(f"Available Departments: {DEPARTMENTS}")
                    while True:
                        new_value = input("ENTER NEW DEPARTMENT : ").upper()
                        if new_value == student[2]:
                            no_changes = True
                            break
                        elif new_value in DEPARTMENTS:
                            success = student_service.update_student(
                                roll_no, "department", new_value
                            )
                            break
                        else:
                            print("Please select a valid department from the list.")

                elif update_input == 4:
                    while True:
                        try:
                            new_value = int(input("ENTER NEW AGE : "))
                            if new_value == student[3]:
                                no_changes = True
                                break
                            elif 1 <= new_value <= 100:
                                success = student_service.update_student(
                                    roll_no, "age", new_value
                                )
                                break
                            else:
                                print("Please enter an age between 1 and 100.")
                        except ValueError:
                            print("Please enter age using number.")

                elif update_input == 5:
                    while True:
                        new_value = input("ENTER NEW EMAIL : ")
                        if new_value == student[4]:
                            no_changes = True
                            break
                        elif (
                            "@" in new_value
                            and "." in new_value
                            and not new_value.startswith("@")
                            and not new_value.endswith("@")
                            and not new_value.startswith(".")
                            and not new_value.endswith(".")
                        ):
                            success = student_service.update_student(
                                roll_no, "email", new_value
                            )
                            break
                        else:
                            print(
                                "Please enter a valid email address (e.g., gopinath23@gmail.com)."
                            )

                elif update_input == 6:
                    while True:
                        new_value = input("ENTER NEW PHONE NO : ")
                        if new_value == student[5]:
                            no_changes = True
                            break
                        elif new_value.isdigit() and len(new_value) == 10:
                            success = student_service.update_student(
                                roll_no, "phone", new_value
                            )
                            break
                        else:
                            print("Please enter a valid 10-digit phone number.")
                else:
                    print("INVALID CHOICE")
                    continue
                if success:
                    print("STUDENT DETAILS UPDATED SUCCESSFULLY")
                elif no_changes:
                    print("NO CHANGES MADE")
                else:
                    print("STUDENT DETAIL UPDATING FAILED")

        # 4.DELETE STUDENT DETAILS

        elif user_input == 4:
            print("DELETE STUDENT")
            roll_no = get_valid_roll_no("ENTER ROLL NO : ")
            student = student_service.search_student(roll_no)

            if student is None:
                print("STUDENT NOT FOUND")
            else:
                print("=" * 30)
                print("STUDENT INFO")
                print("=" * 30)
                display_student(student)

                print("CONFIRM DELETE : YES or NO")
                delete_confirm = input("CHOOSE = ")
                if delete_confirm == "YES" or delete_confirm == "yes":
                    success = student_service.delete_student(roll_no)
                    if success:
                        print(f"DELETION OF STUDENT {student[1]} SUCCESSFUL")
                    else:
                        print(" DELETION FAILED ")
                else:
                    print("DELETION CANCELLED")

        # 5.LIST OF ALL STUDENTS

        elif user_input == 5:
            print("=" * 50)
            print("  " * 5, "STUDENTS LIST", "  " * 5)
            print("=" * 50)
            students = student_service.students_list()
            if not students:
                print("STUDENTS LIST IS EMPTY")
            else:
                total_students = len(students)
                print(f"TOTAL NO OF STUDENTS {total_students}")
                print("=" * 25)
                for student in students:
                    display_student(student)
                    print("-" * 50)

        # 6.EXIT
        elif user_input == 6:
            print("CHOSE TO EXIT")
            student_service.close()
            break

        else:
            print("\nINPUT VALUABLE FUNCTION NUMBER\n")
