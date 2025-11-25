import streamlit as st
import pandas as pd

# Initialize session state for data storage
if 'students' not in st.session_state:
    st.session_state['students'] = []

st.title("Student Information Portal")

menu = st.sidebar.selectbox("Menu", ["Add Student", "View Students", "Update Student", "Delete Student"])

def get_student_index(rollno):
    for i, student in enumerate(st.session_state['students']):
        if student['Roll Number'] == rollno:
            return i
    return None

if menu == "Add Student":
    st.header("Add New Student")
    with st.form("add_form"):
        name = st.text_input("Name")
        rollno = st.text_input("Roll Number")
        course = st.text_input("Course")
        marks = st.number_input("Marks", min_value=0, max_value=100)
        submitted = st.form_submit_button("Add")
        if submitted:
            st.session_state['students'].append({
                "Name": name,
                "Roll Number": rollno,
                "Course": course,
                "Marks": marks
            })
            st.success("Student added!")

if menu == "View Students":
    st.header("All Students")
    if st.session_state['students']:
        df = pd.DataFrame(st.session_state['students'])
        st.dataframe(df)
    else:
        st.info("No students to display.")

if menu == "Update Student":
    st.header("Update Student Record")
    rollno = st.text_input("Enter Roll Number to Update")
    idx = get_student_index(rollno)
    if idx is not None:
        st.write("Current details:", st.session_state['students'][idx])
        new_name = st.text_input("New Name", value=st.session_state['students'][idx]['Name'])
        new_course = st.text_input("New Course", value=st.session_state['students'][idx]['Course'])
        new_marks = st.number_input("New Marks", min_value=0, max_value=100, value=int(st.session_state['students'][idx]['Marks']))
        if st.button("Update"):
            st.session_state['students'][idx]['Name'] = new_name
            st.session_state['students'][idx]['Course'] = new_course
            st.session_state['students'][idx]['Marks'] = new_marks
            st.success("Student record updated.")
    elif rollno:
        st.error("Roll Number not found.")

if menu == "Delete Student":
    st.header("Delete Student Record")
    rollno = st.text_input("Enter Roll Number to Delete")
    idx = get_student_index(rollno)
    if idx is not None and st.button("Delete"):
        del st.session_state['students'][idx]
        st.success("Student record deleted.")
    elif rollno:
        st.error("Roll Number not found.")