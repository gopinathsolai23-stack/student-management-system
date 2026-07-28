import mysql.connector
import config


# CONNECT DATABASE :
class DatabaseManager:
    def __init__(self):
        self.connection = mysql.connector.connect(
            host=config.HOST,
            user=config.USER,
            password=config.PASSWORD,
            database=config.DATABASE,
            port=config.PORT,
        )
        self.cursor = self.connection.cursor()
        self.create_table()
        print("Database connected successfully.")

    # CREATE TABLE

    def create_table(self):
        query = """ CREATE TABLE IF NOT EXISTS students(
            id INT PRIMARY KEY AUTO_INCREMENT ,
            roll_no VARCHAR(7) NOT NULL UNIQUE,
            name VARCHAR(100) NOT NULL,
            department VARCHAR(50) NOT NULL,
            age INT, 
            email VARCHAR(100) NOT NULL UNIQUE,
            phone VARCHAR(15) NOT NULL UNIQUE 
        ) """
        self.cursor.execute(query)
        self.connection.commit()
        print("Students table is ready.")

    # ADD STUDENT DETAILS

    def add_student(self, student):
        query = """ INSERT INTO students (roll_no, name, department, age, email,phone)
          VALUES (%s, %s, %s, %s, %s, %s)"""
        try:
            self.cursor.execute(
                query,
                (
                    student.roll_no,
                    student.name,
                    student.department,
                    student.age,
                    student.email,
                    student.phone,
                ),
            )
            self.connection.commit()
            return True
        except mysql.connector.Error as error:
            print(error.errno)
            message = str(error).lower()
            if error.errno == 1062:
                if "roll_no" in message:
                    print("ROLL NO ALREADY EXISTS!")
                elif "email" in message:
                    print("EMAIL ALREADY EXISTS!")
                elif "phone" in message:
                    print("PHONE NO ALREADY EXISTS!")
            else:
                print(message)
            return False

    # ALL STUDENTS LIST

    def students_list(self):
        query = """ SELECT roll_no, name, department, age, email, phone 
          FROM students"""
        try:
            self.cursor.execute(query)
            return self.cursor.fetchall()
        except mysql.connector.Error as error:
            print(error)
            return False

    # SEARCH STUDENT

    def search_student(self, roll_no):
        query = """ SELECT roll_no, name, department, age, email, phone
        FROM students
        WHERE roll_no = %s"""
        try:
            self.cursor.execute(query, (roll_no,))
            return self.cursor.fetchone()
        except mysql.connector.Error as error:
            print(error)
            return False

    # UPDATE STUDENT

    def update_student(self, roll_no, field, new_detail):
        allowed_fields = (
            "roll_no",
            "name",
            "department",
            "age",
            "email",
            "phone",
        )
        if field not in allowed_fields:
            print("Invalid field name.")
            return False

        query = f"""UPDATE students SET {field} = %s WHERE roll_no = %s"""
        try:
            self.cursor.execute(query, (new_detail, roll_no))
            self.connection.commit()
            return self.cursor.rowcount == 1
        except mysql.connector.Error as error:
            print(error.errno)
            message = str(error).lower()
            if error.errno == 1062:
                if "roll_no" in message:
                    print("ROLL NO ALREADY EXISTS!")
                elif "email" in message:
                    print("EMAIL ALREADY EXISTS!")
                elif "phone" in message:
                    print("PHONE NO ALREADY EXISTS!")
            else:
                print(message)
            return False

    # DELETE STUDENT

    def delete_student(self, roll_no):
        query = """delete FROM students WHERE roll_no = %s"""
        try:
            self.cursor.execute(query, (roll_no,))
            self.connection.commit()
            return self.cursor.rowcount == 1
        except mysql.connector.Error as error:
            print(error)
            return False

    def close(self):
        if self.connection.is_connected():
            self.cursor.close()
            self.connection.close()
            print("Database connection closed.")


db = DatabaseManager()
