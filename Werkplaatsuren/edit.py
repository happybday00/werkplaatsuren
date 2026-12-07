from database import Database

# Initialize database
database = Database()
database.create_tables()

print("Kies 1: \n [0] edit \n [1] haal weg")

userInput = int(input("Wat wil je? "))

if userInput == 0:
  nameInput = input("Vul naam in: ")
  uid = database.get_uid_from_name(nameInput)

  print(uid)

  if uid: 
    uid = uid[0][0]

    print("Kies 1: \n [0] verrander naam \n [1] verrander docent")
    optionInput = int(input("Wat wil je? "))
    inputInput = input("Type hier de nieuwe verrandering: ")

    if optionInput == 0:
      database.edit_student(uid, name=inputInput)
      print("Naam gewijzigd! Gelukt!")

    elif optionInput == 1:
      database.edit_student(uid, teacher=inputInput)
      print("Docent gewijzigd! Gelukt!")

  else:
    print("Kan leerling niet vinden")