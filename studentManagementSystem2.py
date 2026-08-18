students = []

while True:
    print("\n=== Welcome to the Student Management System ===")
    print("\n")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student Data")
    print("5. Update Student Data")
    print("6. Exit\n")

    choice = int(input("Enter your choice : "))


#add student
    if choice == 1:
        stuId = int(input("Enter student ID : "))
        stuName = input("Enter name : ")
        stuAge = int(input("Enter age : "))
        stuCourse = input("Enter course : ")
        stuMarks = float(input("Enter marks : "))

        student = {
            "id" : stuId,
            "name" : stuName,
            "age" : stuAge,
            "course" : stuCourse,
            "marks" : stuMarks
        }

        students.append(student)
        print("Student added Successfully.")
#show all student list
    elif choice == 2:
        if len(students) == 0:
            print("No students found!")
        else:
            print("=== Students Detail List ===")

            for stu in students:
                print(f"ID : {stu['id']}")
                print(f"Name : {stu['name']}")
                print(f"Age : {stu['age']}")
                print(f"Course : {stu['course']}")
                print(f"Marks : {stu['marks']}")
                print("--------------------------\n")


#search student
    elif choice == 3:
        searchID = int(input("Enter students ID : "))
        found = False
        for stu in students:
            if stu['id'] == searchID:
                print("Student Found!")
                print(f"ID : {stu['id']}")
                print(f"Name : {stu['name']}")
                print(f"Age : {stu['age']}")
                print(f"Course : {stu['course']}")
                print(f"Marks : {stu['marks']}")
                print("--------------------------")

                found = True
                break
        if not found:
            print("Student not found!")


#delete student data
    elif choice == 4:
        searchID = int(input("Enter student id :"))
        found = False
        for stu in students:
            if stu['id'] == searchID:
                students.remove(stu)
                print("Student data removed successfully.")
                found = True
                break
        if not found:
            print("Student not found!")


#update student detail
    elif choice == 5:
        searchID = int(input("Enter student id : "))
        found = False
        for stu in students:
            if stu['id'] == searchID:
                print("\nStudent Found!")
                print("Enter new details !!")

                stu['name'] = input("Enter new name : ")
                stu["age"] = int(input("Enter new age : "))
                stu["course"] = input("Enter new course : ")
                stu['marks'] = float(input("Enter new marks : "))

                print("\n== Student data updated successfully. ==")
                found = True
                break

        if not found: 
            print("Student not found!")


#tata byby
    elif choice == 6:
        print("Thanks for using Student Management System.")
        break


#my that one choice was wrong yrrr
    else:
        print("Invalid Choice! Please try again.")
