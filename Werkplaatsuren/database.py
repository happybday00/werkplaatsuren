import sqlite3

# OOP Database class
class Database:
  # Initialization
  def __init__(self):
    self.connection = sqlite3.connect("data.db")
    self.connection.execute("PRAGMA foreign_keys = ON")
    self.cursor = self.connection.cursor()

  # Creates the tables: students and attendance
  def create_tables(self):
    self.cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
      id INTEGER PRIMARY KEY,
      name TEXT,
      uid TEXT UNIQUE,
      teacher TEXT,
      student_class TEXT
    )
    """)

    self.cursor.execute("""
    CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER PRIMARY KEY,
    student_id INTEGER,
    arrival DATETIME,
    departure DATETIME,
    FOREIGN KEY (student_id) REFERENCES students(id)
    )
    """)

    self.connection.commit()

  # Delete all data (testing)
  def clear_students(self):
    self.cursor.execute("DELETE FROM students")
    self.connection.commit()

  def clear_attendance(self):
    self.cursor.execute("DELETE FROM attendance")
    self.connection.commit()

  # ------------------
  # STUDENT FUNCTIONS
  # ------------------

  # Adds a student to the database
  def add_student(self, name, uid, teacher, student_class):
    self.cursor.execute(
        "INSERT INTO students (name, uid, teacher, student_class) VALUES (?, ?, ?, ?)",
        (name, uid, teacher, student_class)
    )
    
    self.connection.commit()

  # Edits a students name or/and teacher
  def edit_student(self, uid, name=None, teacher=None, student_class=None):
    if name:
      self.cursor.execute(
        "UPDATE students SET name = ? WHERE uid = ?",
        (name, uid)
      )

    if teacher:
      self.cursor.execute(
        "UPDATE students SET teacher = ? WHERE uid = ?",
        (teacher, uid)
      )

    if student_class:
      self.cursor.execute(
        "UPDATE students SET student_class = ? WHERE uid = ?",
        (student_class, uid)
      )

    self.connection.commit()

  # Finds a student with and uid and returns a name
  def find_student(self, uid):
    self.cursor.execute(
      "SELECT name FROM students WHERE uid = ?",
      (uid,)
    )

    student = self.cursor.fetchone()


    if student:
      return student

    return None

  # Getting the uid from a name
  def get_uid_from_name(self, name):
    self.cursor.execute(
        "SELECT uid FROM students WHERE name = ?",
        (name,)
    )

    student = self.cursor.fetchone()

    print(student)

    if student:
      return student

    return None

  # ---------------------
  # ATTENDANCE FUNCTIONS
  # ---------------------

