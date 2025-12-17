import streamlit as st

st.set_page_config(page_title="Grade Calculator", layout="centered")

st.title("📊 Student Grade Calculator")

# Input number of subjects
num_subjects = st.number_input("Enter number of subjects:", min_value=1, max_value=10, step=1)

# Dictionary to store subject names and marks
subjects = {}
marks = {}

# Create input fields for each subject
col1, col2 = st.columns(2)

for i in range(num_subjects):
    with col1 if i % 2 == 0 else col2:
        subject_name = st.text_input(f"Subject {i+1} name:", key=f"subject_{i}")
        subject_marks = st.number_input(f"Marks in {subject_name or f'Subject {i+1}'}:", 
                                       min_value=0.0, max_value=100.0, step=0.5, key=f"marks_{i}")
        
        if subject_name:
            subjects[subject_name] = subject_marks
            marks[subject_name] = subject_marks

# Calculate and display results
if subjects:
    st.divider()
    st.subheader("📈 Results")
    
    col_subject, col_marks, col_percentage = st.columns(3)
    
    with col_subject:
        st.write("**Subject**")
    with col_marks:
        st.write("**Marks**")
    with col_percentage:
        st.write("**Percentage**")
    
    total_marks = 0
    total_percentage = 0
    
    for subject, mark in marks.items():
        percentage = mark
        total_marks += mark
        total_percentage += percentage
        
        with col_subject:
            st.write(subject)
        with col_marks:
            st.write(f"{mark}")
        with col_percentage:
            st.write(f"{percentage:.2f}%")
    
    st.divider()
    
    avg_percentage = total_percentage / len(marks) if marks else 0
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Marks", f"{total_marks:.2f}")
    col2.metric("Average Percentage", f"{avg_percentage:.2f}%")
    col3.metric("Total Subjects", len(marks))
    st.divider()
    st.subheader("📊 Grades")

    for subject, mark in marks.items():
        grade = ""
        if mark >= 90:
            grade = "A"
        elif mark >= 80:
            grade = "B"
        elif mark >= 70:
            grade = "C"
        elif mark >= 60:
            grade = "D"
        else:
            grade = "F"

        st.write(f"{subject}: {mark:.2f} / 100 - Grade: {grade}")