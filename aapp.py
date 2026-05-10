# --- STUDENT: TAKE TEST ---
elif menu == "Student: Take Test":
    st.header("📝 Student Quiz")
    
    if not st.session_state.mcqs:
        st.warning("No questions uploaded yet. Please ask your teacher to upload the test.")
    else:
        # We only start the form if mcqs exist to avoid the "Missing Submit Button" error
        with st.form("quiz_form"):
            student_name = st.text_input("Enter Your Name")
            responses = {}
            
            for i, q in enumerate(st.session_state.mcqs):
                st.write(f"**Q{i+1}: {q['Question']}**")
                # Creating options list safely
                options = [q.get('Option A',''), q.get('Option B',''), q.get('Option C',''), q.get('Option D','')]
                responses[i] = st.radio(f"Select answer for Q{i+1}", options, key=f"q_{i}")
            
            submitted = st.form_submit_button("Submit Test")
            
            if submitted:
                if not student_name:
                    st.error("Please enter your name before submitting.")
                else:
                    score = 0
                    for i, q in enumerate(st.session_state.mcqs):
                        if responses[i] == q.get('Answer'):
                            score += 1
                    
                    # Save result
                    result = {"Name": student_name, "Score": f"{score}/{len(st.session_state.mcqs)}"}
                    st.session_state.student_results.append(result)
                    st.success(f"Thank you, {student_name}! Your test has been submitted.")
