
print("###WELCOME TO THE STUDENT MANAGEMENT SYSTEM\n")

class StudentManagementSystem:
    def __init__(self):
        self.student_list = {}

    #Add Student
    def add_student(self):

        while True:
            try:
                student_id = input("Enter student ID: ").strip().upper()
                if student_id == "":
                    print("Space cannot be blank")
                    continue
                elif not student_id.isalnum() or len(student_id) != 5:
                    print("Invalid ID, it must be alphanumeric")
                    continue
                elif student_id in self.student_list:
                    print("Student ID already exist")
                    continue

                student_name = input("Enter full name: ").title()
                if student_name == "" or not student_name.replace(" ","").isalpha():
                    print("Name cannot be empty and must be alphabets")
                    continue

                student_age_str = input("Enter student age: ")
                if student_age_str == "" or not student_age_str.isdigit():
                    print("Age cannot be empty")
                    continue
                student_age = int(student_age_str)

                student_course = input("Enter student course: ").title()
                if student_course == "" or not student_course.replace(" ","").isalpha():
                    print("Course cannot be empty and must be alphabets")
                    continue
                break

            except Exception as error:
                print(f"Error: {error}")


        #add information to dictionary in list

        self.student_list[student_id] = {"name": student_name,"age": student_age,"course": student_course}
        print("Information added successfully")

    #view students in list
    def view_student(self):
        if len(self.student_list) == 0:
            print("There's no information to display at this time")
            return

        for student_id,information in self.student_list.items():
            print("Student ID:", student_id)
            print(f"Student Name: {information["name"]}")
            print(f"Student Age: {information["age"]}")
            print(f"Student Course: {information["course"]}")
            return


    #Search of student
    def search(self):
        if len(self.student_list) == 0:
            print("Empty Data")
            return

        student_id = input("Enter student ID: ").strip().upper()
        while student_id == "" or student_id not in self.student_list:
            print("Invalid command")
            student_id = input("Enter student ID: ").strip().upper()
        student_info = self.student_list[student_id]
        for information, details in student_info.items():
            print(f"{student_id} = {information}: {details}")

    #student details update
    def update(self):
        if len(self.student_list) == 0:
            print("Empty Data")
            return
        student_id = input("Enter student ID: ").strip().upper()
        while student_id == "" or student_id not in self.student_list:
            print("Invalid command")
            student_id = input("Enter student ID: ").strip().upper()
        if student_id in self.student_list:
            choice = input("what details would you like to update?(Age,Name or Course: ").lower().strip()
            while choice == "" or choice not in ["name","age","course"]:
                choice = input("what details would you like to update?(Age,Name or Course: ").lower().strip()
            # for student_id in self.student_list:
            if choice == "name":
                student_name = input("enter new student name: ")
                while student_name == "" or not student_name.replace(" ","").isalpha():
                    student_name = input("enter new student name: ")
                self.student_list[student_id][choice] = student_name
            elif choice == "age":
                student_age_str = input("enter new student age: ")
                while student_age_str == "" or not student_age_str.isdigit():
                    student_age_str = input("enter new student age: ")
                student_age = int(student_age_str)
                self.student_list[student_id][choice] = student_age
            elif choice == "course":
                student_course = input("enter new student course: ")
                while student_course == "" or not student_course.replace(" ","").isalpha():
                    student_course = input("enter new student course: ")
                self.student_list[student_id][choice] = student_course

        print("Information updated successfully")

    #Remove student from system
    def remove_student(self):
        if len(self.student_list) == 0:
            print("Empty Data")
            return
        student_id = input("Enter student ID: ").strip().upper()
        while student_id == "" or student_id not in self.student_list:
            print("Invalid command")
            student_id = input("Enter student ID: ").strip().upper()
        del self.student_list[student_id]
        print("Information has been removed successfully")

    #Now to run the system
    def run(self):

        options = {
            "1": "Add Student",
            "2": "View Students",
            "3": "Search Students",
            "4": "Update Information",
            "5": "Remove Information",
            "6": "Exit"
        }
        for key,values in options.items():
            print(f"{key}: {values}")

        choice = input("Enter choice from option: ").strip()
        while True:
            if choice == "":
                print("Choice cannot be empty")
                choice = input("Enter choice from option: ").strip()
            elif choice.isdigit() and choice in options:
                if choice == "1":
                    self.add_student()
                    break
                elif choice == "2":
                    self.view_student()
                    break
                elif choice == "3":
                    self.search()
                    break
                elif choice == "4":
                    self.update()
                    break
                elif choice == "5":
                    self.remove_student()
                    break
                else:
                    print("Bye...")
                    break
            else:
                print("Invalid choice")
                break

        should_continue = input("Do you want to continue? (Yes?no): ").lower().strip()
        while should_continue == "" or should_continue not in ["yes","no"]:
            print("Invalid Command")
            should_continue = input("Do you want to continue? (Yes?no): ").lower().strip()
        if should_continue == "no":
            print("Thanks, see you soon")
            return
        else:
            self.run()


student1 = StudentManagementSystem()
student1.run()
