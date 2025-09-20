import sqlite3
from datetime import datetime
conn = sqlite3.connect('attendance')
cursor = conn.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS attendance(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	name TEXT,
	roll INTEGER,	
	date TEXT NOT NULL,
	status TEXT,
	UNIQUE(roll, date)	
)
''')
conn.commit()

def add_attendance():
	name = input("Enter your Name : ")
	roll = input("Enter your Roll Number : ")
	while True:
		date_input = input("Enter Date (yyyy-mm-dd) : ").strip()
		try:
			date = datetime.strptime(date_input, "%Y-%m-%d").date()
			break
		except ValueError:
			print("Invalid date format! Please enter as YYYY-MM-DD.")
	status = ""
	while status not in ("Present", "Absent"):
		print("Status must be 'Present' or 'Absent'")
		status = input("Enter Status (Present/Absent) : ").strip().capitalize()
	
		
	try:
		cursor.execute("INSERT INTO attendance (name, roll, date, status) VALUES (?, ?, ?, ?)", (name, roll, date, status))

		conn.commit()
		print("Attendance added Successfully")
	except sqlite3.IntegrityError:
		print(f"Attendance for Roll {roll} on {date} already exists.")

def view_attendance():
	cursor.execute("SELECT * FROM attendance")
	rows = cursor.fetchall()
	for row in rows:
		id, name, roll, date, status = row
		print(f"Name = {name} | roll = {roll} | date = {date} | status = {status}")

def filter_by_date():
	while True:
		date_input = input("enter the date (yyyy/mm/dd) : ").strip()
		try:
			date = datetime.strptime(date_input, "%Y-%m-%d").date()
			break
		except ValueError:
			print("Invalid date format! Please enter as YYYY-MM-DD.")


	cursor.execute("SELECT * FROM attendance WHERE date = ?", (date,))
	rows = cursor.fetchall()
	if rows:
		for row in rows:
			id, name, roll, date, status = row
			print(f"Name = {name} | roll = {roll} | date = {date} | status = {status}")
	else:
		print("No records found for that date")

def filter_by_roll():
	roll = int(input("Enter the roll number: "))
	cursor.execute("SELECT * FROM attendance WHERE roll = ?", (roll,))
	rows = cursor.fetchall()
	if rows:
		for row in rows:
			id, name, roll, date, status = row
			print(f"Name = {name} | roll = {roll} | date = {date} | status = {status}")
	else:
		print("No records found for that Roll Number")

def menu():
	while True:
		print("\n ATTENDANCE TRACKIMG SYSTEM")
		print("\n 1. ADD ATTENDANCE")
		print("\n 2. VIEW ALL RECORDS")
		print("\n 3. Filter by Date")
		print("\n 4. Filter by Roll Number")
		print("\n 5. Exit")
		
		choice = input("Enter your choice (1 - 5) : ")

		if choice == '1':
			add_attendance()
		elif choice == '2':
			view_attendance()
		elif choice == '3':
			filter_by_date()
		elif choice == '4':
			filter_by_roll()
		elif choice == '5':
			print("Exiting Attendance Tracker, GoodBye ")
			break
		else:
			print("Invalid Input, Please enter correct Input")

menu()
	