# 🎓 Student Management System

A simple command-line Student Management System built using Python and MySQL.

This project allows users to manage student records by performing CRUD (Create, Read, Update, Delete) operations through an interactive menu. It was developed to strengthen my understanding of Python, Object-Oriented Programming (OOP), MySQL database integration, and software design principles.

---

## 📌 Features

- Add new student records
- Search student by Roll Number
- Update student details
- Delete student records
- View all students
- Input validation
- Duplicate record checking
- Exception handling
- MySQL database integration
- Environment variable support using `.env`

---

## 🛠️ Technologies Used

- Python 3
- MySQL
- mysql-connector-python
- python-dotenv

---

## 📂 Project Structure

```
Student-Management-System/
│
├── main.py
├── menu.py
├── student.py
├── student_service.py
├── database.py
├── config.py
├── requirements.txt
├── .gitignore
├── .env (not included in GitHub)
└── README.md
```

---

## 🗄️ Database

Database Name:

```
student_management
```

Table:

```
students
```

Columns:

| Column | Description |
|---------|-------------|
| id | Auto Increment Primary Key |
| roll_no | Unique Roll Number |
| name | Student Name |
| department | Department |
| age | Age |
| email | Unique Email Address |
| phone | Unique Phone Number |

---

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone <repository-link>
```

### 2. Move into the project folder

```bash
cd Student-Management-System
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create a `.env` file

```
HOST=localhost
USER=your_username
PASSWORD=your_password
DATABASE=student_management
PORT=3306
```

### 5. Create the MySQL database

```sql
CREATE DATABASE student_management;
```

The application will automatically create the `students` table if it does not already exist.

### 6. Run the project

```bash
python main.py
```

---

## 📚 What I Learned

Through this project, I learned:

- Object-Oriented Programming (OOP)
- Connecting Python with MySQL
- CRUD operations
- SQL queries
- Exception handling
- Input validation
- Environment variables using `.env`
- Project organization
- Writing cleaner and more maintainable code

---

## 🚀 Future Improvements

- Login system
- Export student data to CSV
- GUI using Tkinter
- Search students using multiple filters

---

## 👨‍💻 Author

**S. Gopinath (Latchu)**

Aspiring Python Developer passionate about learning software development and building real-world projects.