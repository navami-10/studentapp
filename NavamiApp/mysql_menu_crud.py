import MySQLdb
import sys

# Database Configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'passwd': 'Neelambari10',
    'db': 'studentnav_db'
}

def get_connection():
    try:
        return MySQLdb.connect(**DB_CONFIG)
    except MySQLdb.Error as e:
        print(f"Error connecting to MySQL: {e}")
        sys.exit(1)

def create_student():
    conn = get_connection()
    cursor = conn.cursor()
    
    print("""
--- Add New Student ---""")
    name = input("Name: ")
    email = input("Email: ")
    reg_no = input("Register Number: ")
    dept = input("Department: ")
    
    try:
        sql = "INSERT INTO students_student (name, email, register_number, department, course, batch, status, created_at) VALUES (%s, %s, %s, %s, 'B.Tech', '2024', 'Active', NOW())"
        cursor.execute(sql, (name, email, reg_no, dept))
        conn.commit()
        print("Student added successfully!")
    except MySQLdb.Error as e:
        print(f"Error adding student: {e}")
    finally:
        cursor.close()
        conn.close()

def list_students():
    conn = get_connection()
    cursor = conn.cursor()
    
    print("""
--- Student List ---""")
    try:
        cursor.execute("SELECT id, name, register_number, department FROM students_student LIMIT 10")
        results = cursor.fetchall()
        print(f"{'ID':<5} {'Name':<20} {'Reg No':<15} {'Dept':<15}")
        print("-" * 60)
        for row in results:
            print(f"{row[0]:<5} {row[1]:<20} {row[2]:<15} {row[3]:<15}")
    except MySQLdb.Error as e:
        print(f"Error fetching students: {e}")
    finally:
        cursor.close()
        conn.close()

def update_student():
    print("""
--- Update Student ---""")
    student_id = input("Enter Student ID to update: ")

    conn = get_connection()
    cursor = conn.cursor()

    # Check if student exists
    try:
        cursor.execute("SELECT id FROM students_student WHERE id = %s", (student_id,))
        if cursor.fetchone() is None:
            print("Student not found.")
            return
    except MySQLdb.Error as e:
        print(f"Error checking student: {e}")
        return
    finally:
        cursor.close()

    while True:
        print("\nWhich field to update?")
        print("1. Name")
        print("2. Email")
        print("3. Register Number")
        print("4. Department")
        print("5. Back to Main Menu")
        
        choice = input("Enter choice: ")
        
        field_to_update = None
        if choice == '1':
            field_to_update = "name"
        elif choice == '2':
            field_to_update = "email"
        elif choice == '3':
            field_to_update = "register_number"
        elif choice == '4':
            field_to_update = "department"
        elif choice == '5':
            break
        else:
            print("Invalid choice, try again.")
            continue

        new_value = input(f"Enter new {field_to_update.replace('_', ' ')}: ")
        
        cursor = conn.cursor()
        try:
            sql = f"UPDATE students_student SET {field_to_update} = %s WHERE id = %s"
            cursor.execute(sql, (new_value, student_id))
            conn.commit()
            if cursor.rowcount > 0:
                print("Student updated successfully!")
            else:
                print("Student not found.")
        except MySQLdb.Error as e:
            print(f"Error updating student: {e}")
        finally:
            cursor.close()
    
    conn.close()

def delete_student():
    conn = get_connection()
    cursor = conn.cursor()
    
    print("""
--- Delete Student ---""")
    student_id = input("Enter Student ID to delete: ")
    
    try:
        sql = "DELETE FROM students_student WHERE id = %s"
        cursor.execute(sql, (student_id,))
        conn.commit()
        if cursor.rowcount > 0:
            print("Student deleted successfully!")
        else:
            print("Student not found.")
    except MySQLdb.Error as e:
        print(f"Error deleting student: {e}")
    finally:
        cursor.close()
        conn.close()

def main():
    while True:
        print("""
=== MySQL Student CRUD ===""")
        print("1. Add Student")
        print("2. List Students (Top 10)")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == '1':
            create_student()
        elif choice == '2':
            list_students()
        elif choice == '3':
            update_student()
        elif choice == '4':
            delete_student()
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
