# Student Management System

A simple and efficient Python-based Student Management System that allows you to manage student records through a command-line interface.

## Features

- **Add Students**: Add new student records with name, age, and grade
- **View Students**: Display all student records in a formatted table
- **Update Students**: Modify existing student information
- **Delete Students**: Remove student records from the database
- **Search Students**: Find students by name or partial name
- **Persistent Storage**: Uses SQLite database for data persistence

## Technologies Used

- **Python 3.x**: Core programming language
- **SQLite**: Lightweight database for data storage
- **Command Line Interface**: Simple and intuitive text-based interface

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/student-management-system.git
   cd student-management-system
   ```

2. **Run the application**:
   ```bash
   python student_db.py
   ```

## Usage

When you run the application, you'll see a menu with the following options:

```
=== Student Database ===
1. View Students
2. Add Student
3. Update Student
4. Delete Student
5. Search Student
6. Exit
```

### Example Usage

1. **Add a student**:
   - Choose option 2
   - Enter name: "John Doe"
   - Enter age: 20
   - Enter grade: "A"

2. **View all students**:
   - Choose option 1
   - Displays all students in a formatted table

3. **Search for students**:
   - Choose option 5
   - Enter search term: "John"
   - Shows all students with "John" in their name

## Database Structure

The system uses a SQLite database with the following table structure:

```sql
CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    grade TEXT
);
```

## File Structure

```
student-management-system/
├── student_db.py      # Main application file
├── students.db        # SQLite database file (auto-created)
├── README.md          # Project documentation
├── .gitignore         # Git ignore file
└── requirements.txt   # Python dependencies
```

## Requirements

- Python 3.6 or higher
- No additional packages required (uses built-in sqlite3 module)

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is open source and available under the [MIT License](LICENSE).

## Future Enhancements

- [ ] Web-based interface using Flask or Django
- [ ] Export data to CSV/Excel
- [ ] Import data from CSV files
- [ ] Student photo support
- [ ] Advanced search and filtering
- [ ] User authentication system
