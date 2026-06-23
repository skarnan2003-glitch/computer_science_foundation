students= []

def calculate_percentage(attended, total):
  if total == 0:
    return 0
  return (attended / total)*100

def add_attendence():
  name = input("enter student name:")
  student_id = input("enter student id:")
  attended = int(input("enter class attended:"))
  total = int (input("enter total class:"))

  student= {
      "name":name,
      "id":student_id,
      "attended":attended,
      "total":total
    }

  students.append(student)
  print("attendance record added sucessfully\n")

def view_records():
  if len(students)== 0:
    print("no records available.\n")
    return
  print("\n Attendence records")
  print("---------------------------------------------------")

  for student in students:
    percentage = calculate_percentage(
        student["attended"],
        student["total"]
    )

    print(f"ID: {student['id']}")
    print(f"Name: {student['name']}")
    print(f"Class Attended: {student['attended']}")
    print(f"Total Class: {student['total']}")
    print(f"Attendence percentage: {percentage:.2f}%")
    print("--------------------------------------------------")

def search_student():
  student_id = input("enter student id to search:")

  for student in students:
    if student["id"] == student_id:
      percentage = calculate_percentage(
          student["attended"],
          student["total"]
      )

      print("\n student found:")
      print(f"ID: {student['id']}")
      print(f"Name: {student['name']}")
      print(f"Class Attended: {student['attended']}")
      print(f"Total Class: {student['total']}")
      print(f"Attendence percentage: {percentage:.2f}%")
      return
  print("student not found")

def attendend_percentage():
  student_id = input("enter student id:")

  for student in students:
    if student["id"] == student_id:
      percentage = calculate_percentage(
          student["attended"],
          student["total"]
      )

      print(f"Attendence percentage: {percentage:.2f}%\n")
      return
  print("student not found")

def highest_attendence():
  if len(students) == 0:
    print("no records available.\n")
    return

  highest = students[0]
  highest_percentage = calculate_percentage(
      highest["attended"],
      highest["total"]
    )

  for student in students:
      percentage = calculate_percentage(
          student["attended"],
          student["total"]
    )

      if percentage > highest_percentage:
        highest = student
        highest_percentage = percentage

  print("\n highest attendence")
  print(f"student name: {highest['name']}")
  print(f"student id: {highest['id']}")
  print(f"attendence percentage: {highest_percentage:.2f}%\n")

def lowest_attendence():
  if len(students) == 0:
    print("no records available.\n")
    return

  lowest = students[0]
  lowest_percentage = calculate_percentage(
      lowest["attended"],
      lowest["total"]
    )

  for student in students:
      percentage = calculate_percentage(
          student["attended"],
          student["total"]
      )

      if percentage < lowest_percentage:
        lowest = student
        lowest_percentage = percentage

  print("\n lowest attendence")
  print(f"student name: {lowest['name']}")
  print(f"student id: {lowest['id']}")
  print(f"attendence percentage: {lowest_percentage:.2f}%\n")

while True:
  print("===== Student Attendence Management System =====")
  print("1. Add student Attendence")
  print("2. View Attendence Records")
  print("3. Search Student by ID")
  print("4. Calculate Attendence Percentage")
  print("5. Show Highest Attendence")
  print("6. Show Lowest Attendence")
  print("7. EXIT")

  choice = input("enter your choice:")

  if choice == "1":
    add_attendence()
  elif choice == "2":
    view_records()
  elif choice == "3":
    search_student()
  elif choice == "4":
    attendend_percentage()
  elif choice == "5":
    highest_attendence()
  elif choice == "6":
    lowest_attendence()
  elif choice == "7":
    print("Thank You For Using The System")
    break
  else:
    print("invalid choice.please try again \n")