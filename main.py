students = []

def menu():
    print("===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")


while True:

    menu()

    choice = input("\nEnter your choice: ")
    if choice == "1":
    
        name = input("Enter Student Name: ")
        roll = input("Enter Roll Number: ")
        branch = input("Enter Branch: ")
        cgpa = input("Enter CGPA: ")

        student = {
            "Name": name,
            "Roll": roll,
            "Branch": branch,
            "CGPA": cgpa
        }

        students.append(student)
        print("Student Added Successfully!")
    elif choice == "2":

        if len(students) == 0:
            print("No students found.")

        else:
            for student in students:
                print("-" * 25)
                print("Name   :", student["Name"])
                print("Roll   :", student["Roll"])
                print("Branch :", student["Branch"])
                print("CGPA   :", student["CGPA"])
    elif choice == "3":
        search_roll = input("enter roll no.:")
        found = False

        for student in students:
            if student["Roll"] == search_roll:
                print("Name   :", student["Name"])
                print("Roll   :", student["Roll"])
                print("Branch :", student["Branch"])
                print("CGPA   :", student["CGPA"])
                found = True
                break
        
        if found == False:
               print("Student Not Found")

    elif choice == "4":

            update_roll = input("Enter Roll Number to Update: ")
            found = False
            for student in students:

                if student["Roll"] == update_roll:
                    new_name = input("Enter New Name: ")
                    new_branch = input("enter new branch")
                    new_cgpa =input ("enter new cgpa")
                    student["Name"] = new_name
                    student["Branch"] = new_branch
                    student["CGPA"] = new_cgpa
                    print("Student Updated Successfully!")
                    found =True
                    break
        
            if found == False:
                print("Student Not Found")
    elif choice == '5':
         delete_roll = input("Enter Roll Number to Delete: ")
         for student in students:
              if student["Roll"] == delete_roll:
                students.remove(student)
                print("Student Deleted Successfully!")
                found = True
                break
         if found == False:
            print("Student Not Found")           
    elif choice == '6':
         print("thankyou")
         break
    
        
   

        # Add Student


    