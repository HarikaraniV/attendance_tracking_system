import streamlit as st
import sqlite3
from datetime import datetime, date


conn = sqlite3.connect('attendance', check_same_thread=False)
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
	st.subheader("Add Attendance")
	name = st.text_input("Enter your name : ")
	roll = st.number_input("Enter your Roll Number : ", step=1)
	selected_date = st.date_input("Enter the date", date.today())
	status = st.radio("Select the status", ["Present","Absent"])

	if st.button("submit"):
		if name.strip() == "":
			st.error("Please enter a name: ")
			return
		if roll == 0:
			st.error("Please enter a valid roll number: ")
			return


		try:
			cursor.execute("INSERT INTO attendance (name, roll, date, status) VALUES (?, ?, ?, ?)", (name, roll, str(selected_date), status))

			conn.commit()
			st.success("Attendance added Successfully")
		except sqlite3.IntegrityError:
			st.warning(f"Attendance for Roll {roll} on {selected_date} already exists.")

def view_attendance():
	st.subheader("All Attendance Records")
	cursor.execute("SELECT * FROM attendance")
	rows = cursor.fetchall()
	if rows:
		for row in rows:
		
			st.info(f"ID: {row[0]} | Name: {row[1]} | Roll: {row[2]} | Date: {row[3]} | status: {row[4]}")
	
	else:
		st.warning("No records found.")

def filter_by_date():
	st.subheader("Filter by Date")
	selected_date = st.date_input("Select a date to filter")
	if st.button("Filter"):
		cursor.execute("SELECT * FROM attendance WHERE date = ?", (str(selected_date),))		
	rows = cursor.fetchall()
	if rows:
		for row in rows:
			st.info(f"ID: {row[0]} | Name: {row[1]} | Roll: {row[2]} | Date: {row[3]} | status: {row[4]}")
	else:
		st.warning("No records found for that date")

def filter_by_roll():
	st.subheader("Filter by Roll Number")
	roll = st.number_input("Enter the roll number: ", step=1)
	if st.button("Search by roll"):
		cursor.execute("SELECT * FROM attendance WHERE roll = ?", (roll,))
		rows = cursor.fetchall()
		if rows:
			for row in rows:
				st.info(f"ID: {row[0]} | Name: {row[1]} | Roll: {row[2]} | Date: {row[3]} | status: {row[4]}")
		else:
			st.warning("No records found for that Roll Number")

def menu():
	st.title("Attendance Tracking System")
	choice = st.sidebar.selectbox("Select an option : ", [
		"ADD ATTENDANCE",
		"VIEW ALL RECORDS",
		"Filter by Date",
		"Filter by Roll Number",
		"Exit"
	])
		
		

	if choice == "ADD ATTENDANCE":
		add_attendance()
	elif choice == "VIEW ALL RECORDS":
		view_attendance()
	elif choice == "Filter by Date":
		filter_by_date()
	elif choice == "Filter by Roll Number":
		filter_by_roll()
	elif choice == "Exit":
		st.success("Exiting Attendance Tracker, GoodBye ")
			

menu()


