import streamlit as st
import pandas as pd

# Set up page config
st.set_page_config(page_title="Student Quiz App", layout="centered")

# Initialize session state for storing data
if 'mcqs' not in st.session_state:
    st.session_state.mcqs = []
if 'student_results' not in st.session_state:
    st.session_state.student_results = []

st.title("🎓 MCQ Test Portal")

# Sidebar for Navigation
menu = st.sidebar.selectbox("Menu", ["Student: Take Test", "Teacher: Upload MCQs", "Admin: View Results"])

# --- TEACHER: UPLOAD MCQS ---
if menu == "Teacher: Upload MCQs":
    st.header("📤 Upload Questions")
    st.info("Upload a CSV file with columns: Question, Option A, Option B, Option C, Option D, Answer")
    uploaded_file = st.file_uploader("Choose a CSV file", type="csv")
    
    if uploaded_file:
        df = pd.read_csv(uploaded_file)
        st.session_state.mcqs = df.to_dict('records')
        st.success(f"Successfully uploaded {len(st.session_state.mcqs)} questions!")

# --- STUDENT: TAKE TEST ---
elif menu == "Student: Take Test":
    st.header("📝 Student Quiz")
    if not st.session_state.mcqs:
        st.warning("No questions uploaded yet. Please ask your teacher to upload the test.")
    else:
        with st.form("quiz_form"):
            student_name = st.text_input("Enter Your Name")
            responses = {}
            
            for i, q in enumerate(st.session_state.mcqs):
                st.write(f"**Q{i+1}: {q['Question']}**")
                options = [q['Option A'], q['Option B'], q['Option C'], q['Option D']]
                responses[i] = st.radio(f"Select answer for Q{i+1}", options, key=f"q_{i}")
            
            submitted = st.form_submit_button("Submit Test")
            
            if submitted:
                if not student_name:
                    st.error("Please enter your name before submitting.")
                else:
                    score = 0
                    for i, q in enumerate(st.session_state.mcqs):
                        if responses[i] == q['Answer']:
                            score += 1
                    
                    # Save result
                    result = {"Name": student_name, "Score": f"{score}/{len(st.session_state.mcqs)}"}
                    st.session_state.student_results.append(result)
                    st.success(f"Thank you, {student_name}! Your test has been submitted.")

# --- ADMIN: VIEW RESULTS ---
elif menu == "Admin: View Results":
    st.header("📊 Student Performance")
    password = st.text_input("Enter Admin Password", type="password")
    
    # Simple password protection (change 'admin123' to your choice)
    if password == "admin123":
        if st.session_state.student_results:
            results_df = pd.DataFrame(st.session_state.student_results)
            st.table(results_df)
            
            # Option to download results
            csv = results_df.to_csv(index=False).encode('utf-8')
            st.download_button("Download Results as CSV", csv, "results.csv", "text/csv")
        else:
            st.write("No students have taken the test yet.")
    elif password:
        st.error("Incorrect Password")
