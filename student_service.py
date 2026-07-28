from database import db


# ADD STUDENT
def add_student(student):
    return db.add_student(student)


# GET ALL STUDENTS


def students_list():
    return db.students_list()


# SEARCH STUDENT


def search_student(roll_no):
    return db.search_student(roll_no)


# UPDATE STUDENT


def update_student(roll_no, field, new_detail):
    return db.update_student(roll_no, field, new_detail)


# DELETE STUDENT


def delete_student(roll_no):
    return db.delete_student(roll_no)


def close():
    db.close()
