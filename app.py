import streamlit as st
from datetime import datetime

# --- Page Configuration ---
st.set_page_config(page_title="Newsletter Generator", layout="wide")
st.title("Think Like a PM Newsletter Generator 🚀")
st.markdown("Fill in the content fields in the sidebar on the left. The final HTML will be generated here.")

# --- Load the HTML Template ---
try:
    with open('template.html', 'r', encoding='utf-8') as f:
        template_str = f.read()
except FileNotFoundError:
    st.error("`template.html` not found. Make sure it is in the same directory as `app.py`.")
    st.stop()

# --- Input Form in the Sidebar ---
with st.sidebar:
    st.header("Newsletter Content Form")
    
    # Section 1: Issue Details
    st.subheader("Issue Details")
    issue_number = st.number_input("Issue Number", min_value=1, step=1, value=52)
    issue_date = st.date_input("Issue Date", value=datetime.now())
    issue_title = st.text_input("Issue Title", placeholder="e.g., Mastering Product-Market Fit")

    # Section 2: PM Dictionary
    st.subheader("PM Dictionary Card")
    pm_dictionary_heading = st.text_input("Dictionary Card Heading", placeholder="e.g., Product-Market Fit")
    what_it_means = st.text_area("What it means Content", height=150)
    why_it_matters = st.text_area("Why it matters Content", height=150)
    real_world_main = st.text_input("Real-world Example Main Text", placeholder="e.g., Superhuman's PMF Engine")
    real_world_secondary = st.text_input("Real-world Example Secondary Text", placeholder="e.g., How they found PMF by focusing on disappointed users")

    # Section 3: Today's Lesson
    st.subheader("Today's Lesson")
    todays_lesson_heading = st.text_input("Lesson Heading", placeholder="e.g., How to Measure PMF")
    the_challenge = st.text_area("The Challenge Content", height=150)
    
    st.markdown("---")
    
    # --- DYNAMIC FRAMEWORK LIST ---
    # **** THE FIX: This widget is now OUTSIDE the form ****
    # It will now trigger an immediate rerun when its value changes.
    num_framework_points = st.number_input("How many framework bullet points?", min_value=1, max_value=10, step=1, value=1, key="num_points")
    
    with st.form("content_form"):
        # The text_input fields for the bullet points are created INSIDE the form
        st.markdown("**Framework/Details List**")
        framework_points = []
        for i in range(num_framework_points):
            point = st.text_input(f"Bullet Point #{i+1}", key=f"framework_{i}")
            framework_points.append(point)
        
        st.markdown("---")
        tips_content = st.text_area("Tips Content", height=100)

        # Section 4: Interview Mastery
        st.subheader("Interview Mastery")
        pm_interview_question = st.text_area("PM Interview Question", height=100)
        interview_situation = st.text_area("Sample Answer: Situation")
        interview_task = st.text_area("Sample Answer: Task")
        interview_action = st.text_area("Sample Answer: Action")
        interview_result = st.text_area("Sample Answer: Result")
        full_answer_situation = st.text_area("Example Answer: Situation (Full)", height=150)
        full_answer_task = st.text_area("Example Answer: Task (Full)", height=150)
        full_answer_action = st.text_area("Example Answer: Action (Full)", height=150)
        full_answer_result = st.text_area("Example Answer: Result (Full)", height=150)
        why_it_works = st.text_area("Why This Answer Works Content", height=100)

        # Section 5: Resource Roundup
        st.subheader("Resource Roundup")
        book_one_name = st.text_input("Resource 1: Name")
        book_one_details = st.text_area("Resource 1: Details")
        book_one_url = st.text_input("Resource 1: URL", placeholder="https://...")
        
        book_two_name = st.text_input("Resource 2: Name")
        book_two_details = st.text_area("Resource 2: Details")
        book_two_url = st.text_input("Resource 2: URL", placeholder="https://...")

        # We need to pass the other variables into the form submission logic
        submitted = st.form_submit_button(
            "✨ Generate HTML",
            # Pass all non-form variables as arguments if needed, although Streamlit's state handling should manage this.
        )

# --- Logic to Generate and Display HTML ---
if submitted:
    # Build the HTML for the dynamic framework list
    framework_html_string = ""
    for i, point in enumerate(framework_points):
        if point:
            framework_html_string += f'<p style="margin: 0 0 12px; font-size: 16px; line-height: 1.5; color: #64748B; font-family: -apple-system, BlinkMacSystemFont, \'Segoe UI\', Arial, sans-serif;" class="text-secondary"><strong>{i+1}. {point}</strong></p>\n'

    # Format the date
    formatted_date = issue_date.strftime('%B %d, %Y')

    # Replace all placeholders
    final_html = template_str
    # (All the .replace() calls are the same as before)
    final_html = final_html.replace('{{IssueNumber}}', str(issue_number))
    final_html = final_html.replace('{{IssueDate}}', formatted_date)
    final_html = final_html.replace('{{IssueTitle}}', issue_title)
    final_html = final_html.replace('{{PMDictionaryCardHeading}}', pm_dictionary_heading)
    final_html = final_html.replace('{{WhatItMeansContent}}', what_it_means.replace('\n', '<br>'))
    final_html = final_html.replace('{{WhyItMattersContent}}', why_it_matters.replace('\n', '<br>'))
    final_html = final_html.replace('{{RealWorldExampleMainText}}', real_world_main)
    final_html = final_html.replace('{{RealWorldExampleSecondaryText}}', real_world_secondary)
    final_html = final_html.replace('{{TodaysLessonHeading}}', todays_lesson_heading)
    final_html = final_html.replace('{{TheChallengeContent}}', the_challenge.replace('\n', '<br>'))
    final_html = final_html.replace('{{FrameworkListContent}}', framework_html_string)
    final_html = final_html.replace('{{TipsContent}}', tips_content.replace('\n', '<br>'))
    final_html = final_html.replace('{{PMInterviewQuestion}}', pm_interview_question.replace('\n', '<br>'))
    final_html = final_html.replace('{{InterviewQuestionSituation}}', interview_situation)
    final_html = final_html.replace('{{InterviewQuestionTask}}', interview_task)
    final_html = final_html.replace('{{InterviewQuestionAction}}', interview_action)
    final_html = final_html.replace('{{InterviewQuestionResult}}', interview_result)
    final_html = final_html.replace('{{InterviewQuestionFullAnswerSituation}}', full_answer_situation.replace('\n', '<br>'))
    final_html = final_html.replace('{{InterviewQuestionFullAnswerTask}}', full_answer_task.replace('\n', '<br>'))
    final_html = final_html.replace('{{InterviewQuestionFullAnswerAction}}', full_answer_action.replace('\n', '<br>'))
    final_html = final_html.replace('{{InterviewQuestionFullAnswerResult}}', full_answer_result.replace('\n', '<br>'))
    final_html = final_html.replace('{{WhyThisInterviewAnswerWorksContent}}', why_it_works.replace('\n', '<br>'))
    final_html = final_html.replace('{{BookOneName}}', book_one_name)
    final_html = final_html.replace('{{BookOneDetails}}', book_one_details)
    final_html = final_html.replace('{{BookOneURL}}', book_one_url)
    final_html = final_html.replace('{{BookTwoName}}', book_two_name)
    final_html = final_html.replace('{{BookTwoDetails}}', book_two_details)
    final_html = final_html.replace('{{BookTwoURL}}', book_two_url)

    st.subheader("✅ Your Generated HTML Code")
    st.code(final_html, language='html')

else:
    st.info("⬅️ Fill out the form in the sidebar to get started.")