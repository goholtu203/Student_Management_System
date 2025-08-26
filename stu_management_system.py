students_db = {}
def start():
	while True:
		print(
		"""
		1. Add Student
		2. Delete Student
		3. Update Student record
		4. Get student record
		5. Display student record
		6. Search Student by name
		7. Count Students
		8. Filter by Age
		9. Exit
		"""
		)
		user_choice = int(input("Enter your Choice: "))
		if user_choice == 1:
			add_student()
		elif user_choice == 2:
			delete()
		elif user_choice == 3:
			student_update()
		elif user_choice == 4:
			student_record()
		elif user_choice == 5:
			display_info()
		elif user_choice == 6:
			search_student_by_name()
		elif user_choice == 7:
			count_students()
		elif user_choice == 8:
			filter_by_age()
		elif user_choice == 9:
			break
		else: 
			print("Invalid Command")

def add_student():
	student_id = 1
	name = input("Enter name: ").upper()
	age = int(input("Enter age: "))
	department = input("Enter Department: ")
	key = len(students_db) + 1
	students_db[key] = {"name": name, "age": age, "department":department}
	print(students_db)

def delete():
	student_id = int(input("Enter id: "))
	if student_id in students_db:
		del students_db[student_id]
		print(f"Student with id {student_id} have been deleted")
		print(students_db)
	else:
		print("Id Not found")


def student_update():
	print(
	"""
	1. Update name
	2. Update age
	3. Update department
	""")
	student_id = int(input("Enter id: "))
	if student_id in students_db:
		choice = int(input("Enter choice: "))
		if choice == 1:
			name = input("Enter name to update: ").upper()
			students_db[student_id].update({"name":name})
			print(students_db)
		elif choice == 2:
			age = int(input("Enter age to update: "))
			students_db[student_id].update({"age":age})
			print(students_db)
		elif choice == 3 : 
			department = input("Enter department to update: ")
			students_db[student_id].update({"department": department})
			print(students_db)
		else: 
			print("Invalid option")
	else:
		print("The Entered id does not exist")

def student_record():
	student_id = int(input("Enter Student id: "))
	if student_id in students_db:
		print(f"My name is {students_db[student_id]['name']}, I am {students_db[student_id]['age']} years old, and from {students_db[student_id]['department']} department")
	else: 
		print("Id does not exist")


def display_info():
	print(students_db)


def search_student_by_name():
	name = input("Enter student name: ").upper()
	for student_id,student in students_db.items():
		if name in student['name']:
			print(f"ID: {student_id}, Name: {student['name']}, Age: {student['age']}, Department: {student['department']}")
			break
	else:
		print(f"Student with name {name} does not exist")
	
def count_students():
	print(f"The total number of students in the system is {len(students_db)}")

def filter_by_age():
	age = int(input("Enter age to search: "))
	for student_id, student in students_db.items():
		if age < student["age"]:
			print(f"ID: {student_id}, Name: {student['name']}, Age: {student['age']}")
			break
	else:
		print(f"User above {age} does not exist")




start()
