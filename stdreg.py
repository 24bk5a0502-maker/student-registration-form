import streamlit as st
import sqlite3
import pandas as pd
conn = sqlite3.connect("registration.db", check_same_thread=False)
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS registration (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    phone TEXT,
    gender TEXT,
    course TEXT,
    year INTEGER)""")
conn.commit()
st.title("Student Registration Form")
menu = ["Register", "View Registrations"]
choice = st.sidebar.selectbox("Menu", menu)
if choice == "Register":
    st.subheader("Register New Student")
    name = st.text_input("Full Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone Number")
    gender = st.radio("Gender", ["Male", "Female", "Other"])
    course = st.selectbox("Course", ["CSE", "AIML", "DS", "ECE"])
    year = st.selectbox("Year", [1, 2, 3, 4])
    if st.button("Submit"):
        if name and email and phone:
            cursor.execute(
                "INSERT INTO registration(name,email,phone,gender,course,year) VALUES (?,?,?,?,?,?)",
                (name, email, phone, gender, course, year)  )
            conn.commit()
            st.success("Registration Successful ✅")
        else:
            st.error("Please fill all required fields")
elif choice == "View Registrations":
    st.subheader("Registered Students")
    df = pd.read_sql_query("SELECT * FROM registration", conn)
    st.dataframe(df)
