# Hostel Details Management System

hostel = {}  # Dictionary to store student data

def add_student():
    roll = input("Enter Roll Number: ")
    if roll in hostel:
        print("Student already exists!")
    else:
        name = input("Enter Name: ")
        room = input("Enter Room Number: ")
        course = input("Enter Course: ")
        hostel[roll] = {"Name": name, "Room": room, "Course": course}
        print("Student added successfully!")

def view_students():
    if not hostel:
        print("No student records found.")
    else:
        print("\n--- Hostel Student Records ---")
        for roll, details in hostel.items():
            print(f"Roll: {roll}, Name: {details['Name']}, Room: {details['Room']}, Course: {details['Course']}")

def search_student():
    roll = input("Enter Roll Number to search: ")
    if roll in hostel:
        details = hostel[roll]
        print(f"Found -> Roll: {roll}, Name: {details['Name']}, Room: {details['Room']}, Course: {details['Course']}")
    else:
        print("Student not found.")

def delete_student():
    roll = input("Enter Roll Number to delete: ")
    if roll in hostel:
        del hostel[roll]
        print("Student deleted successfully.")
    else:
        print("Student not found.")

def menu():
    while True:
        print("\n--- Hostel Management System ---")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter choice (1-5): ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Exiting... Thank you!")
            break
        else:
            print("Invalid choice. Try again.")

# Run the program
menu()
