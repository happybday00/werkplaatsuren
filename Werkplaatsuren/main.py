from database import Database

# Initialize database
database = Database()
database.create_tables()

def check_in(uid):
  student = database.find_student(uid)

  if student:
    print(student[0])
  else:
    nameInput = input("Wat is de leerling zijn naam? ")
    teacherInput = input("Wat de leerling zijn docent? (3 LETTERS) ")
    student_classInput = input("Wat is de leerling zijn klas? ")
    database.add_student(uid, nameInput, teacherInput, student_classInput)

check_in("HFJHQHDY")