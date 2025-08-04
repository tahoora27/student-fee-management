import mysql.connector

class StudentFeeManager:
    def __init__(self):
        self.student_id = ''
        self.name = ''
        self.course = ''
        self.hostel = False
        self.transport = False
        self.library = False
        self.base_fee = 0
        self.additional_fees = 0
        self.total_fee = 0

    def input_student_details(self):
        print("\n📚 Welcome to ABC Institute Fee Management System 📚")
        self.student_id = input("Enter Student ID: ")
        self.name = input("Enter Student Name: ")
        print("\nAvailable Courses:")
        print("1. B.Tech - Rs. 60,000")
        print("2. BBA    - Rs. 50,000")
        print("3. BCA    - Rs. 45,000")
        print("4. MBA    - Rs. 70,000")

        course_choice = int(input("Select your course (1-4): "))
        courses = {1: ("B.Tech", 60000), 2: ("BBA", 50000), 3: ("BCA", 45000), 4: ("MBA", 70000)}

        if course_choice in courses:
            self.course, self.base_fee = courses[course_choice]
        else:
            print("❌ Invalid course choice.")
            return

        self.hostel = input("Need Hostel Facility? (yes/no): ").lower() == 'yes'
        self.transport = input("Need Transport Facility? (yes/no): ").lower() == 'yes'
        self.library = input("Need Library Access? (yes/no): ").lower() == 'yes'

    def calculate_total_fee(self):
        self.additional_fees = 0
        if self.hostel:
            self.additional_fees += 20000
        if self.transport:
            self.additional_fees += 10000
        if self.library:
            self.additional_fees += 3000

        self.total_fee = self.base_fee + self.additional_fees

        print("\n💳 ----- FEE DETAILS -----")
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Course:", self.course)
        print("Base Fee: Rs.", self.base_fee)
        print("Additional Services Fee: Rs.", self.additional_fees)
        print("Total Payable Fee: Rs.", self.total_fee)

    def save_to_database(self):
        try:
            db = mysql.connector.connect(
                host="localhost",
                user="root",
                password="your_password_here",  # 🔁 Replace with your password
                database="student_db"           # 🔁 Make sure this DB exists
            )
            cursor = db.cursor()
            sql = """
                INSERT INTO student_fees (
                    student_id, name, course, base_fee,
                    hostel, transport, library,
                    additional_fees, total_fee
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            values = (
                self.student_id, self.name, self.course, self.base_fee,
                self.hostel, self.transport, self.library,
                self.additional_fees, self.total_fee
            )
            cursor.execute(sql, values)
            db.commit()
            print("✅ Fee details saved to database.")
        except mysql.connector.Error as err:
            print("❌ Error saving to database:", err)
        finally:
            if db.is_connected():
                cursor.close()
                db.close()


def main():
    manager = StudentFeeManager()
    while True:
        print("\n===== MENU =====")
        print("1. Enter Student Details")
        print("2. Calculate Total Fee")
        print("3. Save to Database")
        print("4. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("❌ Please enter a valid number.")
            continue

        if choice == 1:
            manager.input_student_details()
        elif choice == 2:
            manager.calculate_total_fee()
        elif choice == 3:
            manager.save_to_database()
        elif choice == 4:
            print("Thank you! Exiting...")
            break
        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
