import sqlite3

DB_FILE = "students.db"

def get_connection():
    return sqlite3.connect(DB_FILE)

def init_db(conn):
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        grade TEXT
    )
    """)
    conn.commit()

def add_student(conn, name, age, grade):
    cursor = conn.cursor()
    cursor.execute("INSERT INTO students (name, age, grade) VALUES (?, ?, ?)", (name, age, grade))
    conn.commit()

def view_students(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, age, grade FROM students ORDER BY id")
    return cursor.fetchall()

def search_students(conn, term):
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, age, grade FROM students WHERE name LIKE ? ORDER BY id", (f"%{term}%",))
    return cursor.fetchall()

def update_student(conn, student_id, name, age, grade):
    cursor = conn.cursor()
    cursor.execute("UPDATE students SET name=?, age=?, grade=? WHERE id=?", (name, age, grade, student_id))
    conn.commit()

def delete_student(conn, student_id):
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()

def print_students(rows):
    if not rows:
        print("\nNo records found.\n")
        return
    print("\nID | Name | Age | Grade")
    print("-" * 25)
    for r in rows:
        print(f"{r[0]} | {r[1]} | {r[2]} | {r[3]}")
    print()

def main():
    conn = get_connection()
    init_db(conn)

    while True:
        print("""
=== Student Database ===
1. View Students
2. Add Student
3. Update Student
4. Delete Student
5. Search Student
6. Exit
""")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            rows = view_students(conn)
            print_students(rows)

        elif choice == "2":
            name = input("Enter name: ").strip()
            age = input("Enter age: ").strip()
            grade = input("Enter grade: ").strip()
            try:
                age_val = int(age) if age else None
            except ValueError:
                print("Invalid age — saving as NULL.")
                age_val = None
            add_student(conn, name, age_val, grade)
            print("✅ Student added.")

        elif choice == "3":
            try:
                sid = int(input("Enter student ID to update: ").strip())
            except ValueError:
                print("Invalid ID.")
                continue
            cursor = conn.cursor()
            cursor.execute("SELECT name, age, grade FROM students WHERE id=?", (sid,))
            row = cursor.fetchone()
            if not row:
                print("No student with that ID.")
                continue
            print(f"Current: Name={row[0]}, Age={row[1]}, Grade={row[2]}")
            name = input("New name (leave blank to keep): ").strip() or row[0]
            age_in = input("New age (leave blank to keep): ").strip()
            age_val = int(age_in) if age_in else row[1]
            grade = input("New grade (leave blank to keep): ").strip() or row[2]
            update_student(conn, sid, name, age_val, grade)
            print("✏️ Student updated.")

        elif choice == "4":
            try:
                sid = int(input("Enter student ID to delete: ").strip())
            except ValueError:
                print("Invalid ID.")
                continue
            delete_student(conn, sid)
            print("❌ Student deleted (if existed).")

        elif choice == "5":
            term = input("Enter name or partial name to search: ").strip()
            rows = search_students(conn, term)
            print_students(rows)

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")

    conn.close()

if __name__ == "__main__":
    main()
