import streamlit as st
from src.ai_service import ask_gemini

st.set_page_config(
    page_title="Smart Student Buddy",
    page_icon="🎓",
    layout="wide"
)

# ==========================================
# SHARED APP STATE
# ==========================================

if "goals" not in st.session_state:
    st.session_state.goals = []

if "subjects" not in st.session_state:
    st.session_state.subjects = [
        "Python",
        "Java",
        "Data Structures",
        "AI / ML"
    ]

if "resources" not in st.session_state:
    st.session_state.resources = []

if "focus_sessions" not in st.session_state:
    st.session_state.focus_sessions = 0

if "quizzes_completed" not in st.session_state:
    st.session_state.quizzes_completed = 0

if "flashcard_decks" not in st.session_state:
    st.session_state.flashcard_decks = 0



# ==========================================
# CINEMATIC APP STYLING
# ==========================================

st.markdown(
    """
    <style>

    /* Main background */
    .stApp {
        background:
            radial-gradient(
                circle at 10% 10%,
                rgba(99, 102, 241, 0.12),
                transparent 30%
            ),
            radial-gradient(
                circle at 90% 20%,
                rgba(168, 85, 247, 0.10),
                transparent 30%
            ),
            linear-gradient(
                135deg,
                #070b14 0%,
                #0f172a 45%,
                #111827 100%
            );
    }

    /* Main content */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 4rem;
        max-width: 1400px;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background:
            linear-gradient(
                180deg,
                #080b14 0%,
                #111827 55%,
                #17142b 100%
            );
        border-right: 1px solid rgba(255,255,255,0.08);
    }

    section[data-testid="stSidebar"] * {
        color: #e5e7eb;
    }

    /* Headings */
    h1, h2, h3 {
        color: #f8fafc !important;
    }

    /* Normal text */
    p, label {
        color: #cbd5e1 !important;
    }

    /* Hero */
    .hero {
        padding: 42px;
        border-radius: 28px;
        margin-bottom: 28px;

        background:
            linear-gradient(
                135deg,
                rgba(30, 41, 59, 0.95),
                rgba(49, 46, 129, 0.80),
                rgba(88, 28, 135, 0.70)
            );

        border: 1px solid rgba(255,255,255,0.12);

        box-shadow:
            0 25px 80px rgba(0,0,0,0.45),
            inset 0 1px 0 rgba(255,255,255,0.08);
    }

    .hero-title {
        font-size: 46px;
        font-weight: 800;
        letter-spacing: -1px;
        margin-bottom: 8px;
        color: white;
    }

    .hero-subtitle {
        font-size: 20px;
        color: #c7d2fe;
        margin-bottom: 12px;
    }

    .hero-tagline {
        font-size: 15px;
        color: #a5b4fc;
        letter-spacing: 2px;
    }

    /* Glass cards */
    .glass-card {
        padding: 25px;
        border-radius: 22px;

        background:
            rgba(15, 23, 42, 0.72);

        border:
            1px solid rgba(255,255,255,0.08);

        box-shadow:
            0 15px 45px rgba(0,0,0,0.25);

        min-height: 150px;

        transition:
            transform 0.25s ease,
            border-color 0.25s ease;
    }

    .glass-card:hover {
        transform: translateY(-5px);
        border-color: rgba(129,140,248,0.45);
    }

    .card-icon {
        font-size: 30px;
        margin-bottom: 8px;
    }

    .card-title {
        font-size: 19px;
        font-weight: 700;
        color: #f8fafc;
        margin-bottom: 6px;
    }

    .card-text {
        font-size: 14px;
        color: #94a3b8;
    }

    /* Section labels */
    .section-label {
        color: #a5b4fc;
        font-size: 13px;
        letter-spacing: 2px;
        text-transform: uppercase;
        margin-bottom: 8px;
    }

    /* Metric cards */
    div[data-testid="stMetric"] {
        background: rgba(15, 23, 42, 0.72);
        border: 1px solid rgba(255,255,255,0.08);
        padding: 18px;
        border-radius: 18px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.20);
    }

    div[data-testid="stMetricLabel"] {
        color: #94a3b8 !important;
    }

    div[data-testid="stMetricValue"] {
        color: #f8fafc !important;
    }

    /* Buttons */
    .stButton > button {
        border-radius: 12px;
        border: 1px solid rgba(129,140,248,0.30);
        background: rgba(79,70,229,0.18);
        color: #eef2ff;
        font-weight: 600;
        transition: all 0.2s ease;
    }

    .stButton > button:hover {
        border-color: rgba(165,180,252,0.70);
        background: rgba(79,70,229,0.35);
        transform: translateY(-2px);
    }

    /* Text inputs */
    .stTextInput input,
    .stTextArea textarea,
    .stNumberInput input {
        background: rgba(15,23,42,0.75) !important;
        color: #f8fafc !important;
        border: 1px solid rgba(255,255,255,0.10) !important;
        border-radius: 12px !important;
    }

    /* Select boxes */
    div[data-baseweb="select"] > div {
        background: rgba(15,23,42,0.75) !important;
        border-radius: 12px !important;
    }

    /* Divider */
    hr {
        border-color: rgba(255,255,255,0.08) !important;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ==========================================
# MAIN TITLE
# ==========================================

st.title("🎓 Smart Student Buddy")
st.write("Your AI-powered college assistant")


# ==========================================
# SIDEBAR MENU
# ==========================================

st.sidebar.title("📚 Smart Student Buddy")

st.sidebar.caption(
    "Your personal AI study command center"
)

option = st.sidebar.radio(
    "Choose a feature:",
    [
    "Home",
    "AI Doubt Solver",
    "Study Planner",
    "Notes Assistant",
    "Quiz Generator",
    "College Assistant",
    "My Goals",
    "Focus Room",
    "Progress Tracker",
    "Subject Hub",
    "Flashcards",
    "Achievements",
    "Exam Countdown",
    "AI Study Coach",
    "My Resources",
    "Settings"
]
)

st.sidebar.divider()

st.sidebar.caption(
    "Learn • Plan • Practice • Improve"
)


# ==========================================
# HOME / DASHBOARD
# ==========================================

if option == "Home":

    st.markdown(
        """
        <div class="hero">
            <div class="hero-title">👋 Welcome back, Student</div>
            <div class="hero-subtitle">Your personal AI-powered study command center.</div>
            <div class="hero-tagline">LEARN • PLAN • PRACTICE • IMPROVE</div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown('<div class="section-label">YOUR DASHBOARD</div>', unsafe_allow_html=True)
    st.subheader("📊 Study Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("🎯 Goals", len(st.session_state.goals))

    with col2:
        st.metric("📚 Subjects", len(st.session_state.subjects))

    with col3:
        st.metric("🔥 Focus Sessions", st.session_state.focus_sessions)

    with col4:
        st.metric("🧠 Quizzes", st.session_state.quizzes_completed)

    st.divider()

    st.markdown('<div class="section-label">QUICK ACCESS</div>', unsafe_allow_html=True)
    st.subheader("⚡ Your Study Tools")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
            <div class="glass-card">
                <div class="card-icon">🤖</div>
                <div class="card-title">AI Doubt Solver</div>
                <div class="card-text">Ask academic questions and get simple AI-powered explanations.</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            """
            <div class="glass-card">
                <div class="card-icon">📅</div>
                <div class="card-title">Study Planner</div>
                <div class="card-text">Create personalized study plans based on your goals and time.</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            """
            <div class="glass-card">
                <div class="card-icon">🧠</div>
                <div class="card-title">Quiz Generator</div>
                <div class="card-text">Generate practice questions and test your understanding.</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
            <div class="glass-card">
                <div class="card-icon">📝</div>
                <div class="card-title">Notes Assistant</div>
                <div class="card-text">Turn your notes into summaries, explanations and exam points.</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            """
            <div class="glass-card">
                <div class="card-icon">🏫</div>
                <div class="card-title">College Assistant</div>
                <div class="card-text">Get practical help with college-related questions.</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            """
            <div class="glass-card">
                <div class="card-icon">🚀</div>
                <div class="card-title">Focus & Progress</div>
                <div class="card-text">Track goals, focus sessions, subjects and study progress.</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.divider()

    st.markdown('<div class="section-label">TODAY</div>', unsafe_allow_html=True)
    st.subheader("🎯 Today's Focus")

    if st.session_state.goals:
        latest_goal = st.session_state.goals[-1]
        st.write(f"**Current goal:** {latest_goal['title']}")
        st.progress(latest_goal["progress"] / 100)
        st.caption(f"Progress: {latest_goal['progress']}% • Target: {latest_goal['target_date']}")
    else:
        st.info("🌱 Create your first goal in My Goals to see it here.")

    st.divider()

    st.markdown('<div class="section-label">ABOUT YOUR STUDY COMPANION</div>', unsafe_allow_html=True)
    st.subheader("✨ Smart Student Buddy")

    st.write(
        "Smart Student Buddy brings your study tools into one intelligent workspace "
        "designed to make studying simpler, more organized and more interactive."
    )

    st.success("💡 Tip: Start with one small study task and build momentum.")


# ==========================================
# AI DOUBT SOLVER
# ==========================================

elif option == "AI Doubt Solver":

    st.header("🤖 AI Doubt Solver")

    st.write(
        "Ask any academic question and get a clear, personalized explanation from Gemini."
    )

    st.markdown(
        '<div class="section-label">YOUR QUESTION</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        subject = st.selectbox(
            "📚 Subject",
            [
                "General",
                "Mathematics",
                "Physics",
                "Chemistry",
                "Computer Science",
                "Python",
                "Java",
                "Data Structures",
                "AI / ML"
            ]
        )

    with col2:
        level = st.selectbox(
            "🎯 Explanation level",
            [
                "Beginner",
                "Intermediate",
                "Advanced"
            ]
        )

    answer_style = st.selectbox(
        "📝 How should I explain it?",
        [
            "Simple explanation",
            "Exam-ready answer",
            "Step-by-step solution",
            "Detailed explanation",
            "Real-world example"
        ]
    )

    question = st.text_area(
        "💬 Enter your question:",
        height=160,
        placeholder=(
            "Example: Explain inheritance in Java with a simple example."
        )
    )

    col1, col2 = st.columns(2)

    with col1:
        solve = st.button(
            "🚀 Solve My Doubt",
            use_container_width=True
        )

    with col2:
        clear = st.button(
            "🧹 Clear",
            use_container_width=True
        )

    if clear:
        st.rerun()

    if solve:

        if question.strip():

            prompt = f"""
You are Smart Student Buddy, an AI academic assistant.

Student's subject: {subject}
Student's level: {level}
Requested explanation style: {answer_style}

Student's question:
{question}

Instructions:

1. Understand the student's question carefully.
2. Give the correct answer.
3. Use simple language appropriate for the selected level.
4. If this is a numerical problem, solve it step by step.
5. Show formulas clearly when required.
6. Give a small example when useful.
7. If the question is related to programming, include a simple code example when useful.
8. If the student asks for an exam answer, structure it neatly with headings and important points.
9. Do not make the explanation unnecessarily complicated.
10. Highlight important points using clear formatting.

Answer in a friendly, student-friendly way.
"""

            with st.spinner("🧠 Gemini is solving your doubt..."):

                try:

                    answer = ask_gemini(prompt)

                    st.markdown(
                        '<div class="section-label">📖 EXPLANATION</div>',
                        unsafe_allow_html=True
                    )

                    st.markdown(answer)

                    st.success(
                        "✅ Doubt solved! You can ask another question anytime."
                    )

                except Exception as e:

                    st.error(
                        "❌ Something went wrong while contacting Gemini."
                    )

                    st.caption(
                        f"Error details: {e}"
                    )

        else:

            st.warning(
                "⚠️ Please enter a question first."
            )
# ==========================================
# STUDY PLANNER
# ==========================================

elif option == "Study Planner":

    st.header("📅 Study Planner")

    st.write(
        "Create a personalized study plan based on your subject, exam date, "
        "available time and learning level."
    )

    st.markdown(
        '<div class="section-label">📚 PLAN YOUR STUDY</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        subject = st.text_input(
            "📖 Subject",
            placeholder="Example: Physics"
        )

        hours = st.number_input(
            "⏰ Study hours per day",
            min_value=1,
            max_value=12,
            value=2
        )

        learning_level = st.selectbox(
            "🎯 Learning level",
            [
                "Beginner",
                "Intermediate",
                "Advanced"
            ]
        )

    with col2:
        exam_date = st.date_input(
            "📅 Exam date"
        )

        study_days = st.number_input(
            "📆 Days you want to study per week",
            min_value=1,
            max_value=7,
            value=5
        )

        priority = st.selectbox(
            "🔥 Priority",
            [
                "Normal",
                "High",
                "Very High"
            ]
        )

    additional_requirements = st.text_area(
        "📝 Additional requirements",
        placeholder=(
            "Example: Include revision, previous questions and mock tests."
        )
    )

    if st.button(
        "🚀 Generate My Study Plan",
        use_container_width=True
    ):

        if subject.strip():

            prompt = f"""
You are Smart Student Buddy, an AI study planner.

Create a realistic and practical study plan for a college student.

Subject: {subject}
Study hours per day: {hours}
Days available per week: {study_days}
Exam date: {exam_date}
Learning level: {learning_level}
Priority: {priority}
Additional requirements: {additional_requirements}

Create the plan with:

1. Topics to study
2. Daily study schedule
3. Time allocation for each topic
4. Short breaks
5. Practice questions
6. Revision sessions
7. Mock-test or self-test time
8. Final revision before the exam

Make the plan realistic.

Use simple language.
Use clear headings.
Use tables or bullet points where useful.
Do not overload the student.
Focus on important topics first.
"""

            with st.spinner("🧠 Creating your personalized study plan..."):

                try:

                    answer = ask_gemini(prompt)

                    st.markdown(
                        '<div class="section-label">📚 YOUR STUDY PLAN</div>',
                        unsafe_allow_html=True
                    )

                    st.markdown(answer)

                    st.success(
                        "✅ Your personalized study plan is ready!"
                    )

                except Exception as e:

                    st.error(
                        "❌ Could not generate the study plan."
                    )

                    st.caption(
                        f"Error details: {e}"
                    )

        else:

            st.warning(
                "⚠️ Please enter a subject first."
            )

# ==========================================
# NOTES ASSISTANT
# ==========================================

elif option == "Notes Assistant":

    st.header("📝 Notes Assistant")

    st.write(
        "Turn your notes into simple explanations, summaries and exam-ready material."
    )

    st.markdown(
        '<div class="section-label">📚 YOUR NOTES</div>',
        unsafe_allow_html=True
    )

    notes = st.text_area(
        "Paste your notes or enter a topic:",
        height=250,
        placeholder="Example: Paste your class notes here..."
    )

    col1, col2 = st.columns(2)

    with col1:
        note_type = st.selectbox(
            "🎯 What do you want?",
            [
                "Simple Explanation",
                "Short Summary",
                "Important Exam Points",
                "Question and Answers",
                "Revision Notes",
                "Flashcard-style Notes"
            ]
        )

    with col2:
        difficulty = st.selectbox(
            "📖 Explanation level",
            [
                "Very Simple",
                "Beginner",
                "Intermediate",
                "Advanced"
            ]
        )

    if st.button(
        "✨ Process My Notes",
        use_container_width=True
    ):

        if notes.strip():

            prompt = f"""
You are Smart Student Buddy, an AI study assistant.

Process the student's notes below.

Requested output:
{note_type}

Student level:
{difficulty}

Student notes:
{notes}

Instructions:

1. Keep the information accurate.
2. Do not unnecessarily add unrelated information.
3. Use simple and clear language.
4. Highlight important concepts.
5. Make the result useful for exam preparation.

If the requested format is:

Simple Explanation:
Explain the concepts clearly with small examples.

Short Summary:
Give a concise summary containing only the important information.

Important Exam Points:
Give important definitions, concepts, formulas and points likely to be useful for revision.

Question and Answers:
Create useful questions and their answers from the notes.

Revision Notes:
Create neat, structured revision notes.

Flashcard-style Notes:
Create Question → Answer style revision cards.

Use headings and bullet points where appropriate.
"""

            with st.spinner("🧠 Processing your notes..."):

                try:

                    answer = ask_gemini(prompt)

                    st.markdown(
                        '<div class="section-label">📖 PROCESSED NOTES</div>',
                        unsafe_allow_html=True
                    )

                    st.markdown(answer)

                    st.success(
                        "✅ Your notes are ready!"
                    )

                except Exception as e:

                    st.error(
                        "❌ Could not process your notes."
                    )

                    st.caption(
                        f"Error details: {e}"
                    )

        else:

            st.warning(
                "⚠️ Please enter or paste some notes first."
            )
# ==========================================
# QUIZ GENERATOR
# ==========================================

elif option == "Quiz Generator":

    st.header("🧠 Quiz Generator")

    st.write(
        "Generate an AI-powered practice quiz and test your understanding."
    )

    st.markdown(
        '<div class="section-label">🎯 CREATE YOUR QUIZ</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        quiz_topic = st.text_input(
            "📚 Topic",
            placeholder="Example: Python Functions"
        )

        number_of_questions = st.slider(
            "🔢 Number of questions",
            min_value=3,
            max_value=15,
            value=5
        )

    with col2:
        difficulty = st.selectbox(
            "🎯 Difficulty",
            [
                "Easy",
                "Medium",
                "Hard"
            ]
        )

        question_type = st.selectbox(
            "📝 Question type",
            [
                "Multiple Choice Questions",
                "Short Answer Questions",
                "Mixed Questions"
            ]
        )

    extra_requirements = st.text_area(
        "💡 Additional requirements",
        placeholder="Example: Focus on important exam concepts."
    )

    if st.button(
        "🚀 Generate Quiz",
        use_container_width=True
    ):

        if quiz_topic.strip():

            prompt = f"""
You are Smart Student Buddy, an AI quiz generator.

Create a practice quiz for a college student.

Topic: {quiz_topic}
Number of questions: {number_of_questions}
Difficulty: {difficulty}
Question type: {question_type}
Additional requirements: {extra_requirements}

For multiple-choice questions use this format:

### Question 1
Question text

A. Option A
B. Option B
C. Option C
D. Option D

**Correct Answer:** X

**Explanation:** Explain why the answer is correct.

For short-answer questions use:

### Question 1
Question text

**Answer:** Answer

**Explanation:** Short explanation.

Important instructions:

- Make every question relevant to the topic.
- Avoid duplicate questions.
- Test understanding, not only memorization.
- Keep questions clear.
- Use exam-friendly language.
- Include an answer and explanation for every question.
"""

            with st.spinner("🧠 Creating your quiz..."):

                try:

                    answer = ask_gemini(prompt)

                    st.session_state.quizzes_completed += 1

                    st.markdown(
                        '<div class="section-label">📝 YOUR QUIZ</div>',
                        unsafe_allow_html=True
                    )

                    st.markdown(answer)

                    st.success(
                        f"🏆 Quiz #{st.session_state.quizzes_completed} generated!"
                    )

                except Exception as e:

                    st.error(
                        "❌ Could not generate the quiz."
                    )

                    st.caption(
                        f"Error details: {e}"
                    )

        else:

            st.warning(
                "⚠️ Please enter a topic first."
            )


# ==========================================
# COLLEGE ASSISTANT
# ==========================================
elif option == "College Assistant":

    st.header("🎓 College Assistant")
    st.write(
        "Your AI assistant for college-related questions, planning and student tasks."
    )

    st.markdown(
        '<div class="section-label">🎓 COLLEGE ASSISTANT</div>',
        unsafe_allow_html=True
    )

    task_type = st.selectbox(
        "📝 What do you need help with?",
        [
            "Explain a college concept",
            "Write an email to faculty",
            "Create an assignment outline",
            "Prepare for an exam",
            "Create a presentation outline",
            "Create a college timetable",
            "Improve my study routine",
            "General college advice"
        ]
    )

    student_input = st.text_area(
        "💬 Tell me what you need:",
        height=180,
        placeholder=(
            "Example: I have an exam next week and need a plan for "
            "Physics and Mathematics."
        )
    )

    col1, col2 = st.columns(2)

    with col1:
        tone = st.selectbox(
            "🎯 Response style",
            [
                "Simple and friendly",
                "Professional",
                "Exam-focused",
                "Detailed"
            ]
        )

    with col2:
        output_format = st.selectbox(
            "📋 Output format",
            [
                "Bullet points",
                "Step-by-step",
                "Paragraphs",
                "Table"
            ]
        )

    if st.button(
        "🚀 Ask College Assistant",
        use_container_width=True
    ):
        if student_input.strip():

            prompt = f"""
You are Smart Student Buddy, a helpful AI college assistant.

Student's task:
{task_type}

Student's request:
{student_input}

Preferred response style:
{tone}

Preferred output format:
{output_format}

Instructions:

1. Understand exactly what the student needs.
2. Give a practical and useful response.
3. Use simple language unless the student requests a professional response.
4. Organize the answer clearly.
5. If creating an email, include:
   - Subject
   - Greeting
   - Main message
   - Closing
6. If creating an assignment outline, include:
   - Title
   - Introduction
   - Main sections
   - Conclusion
   - References if appropriate
7. If preparing for an exam, include:
   - Important topics
   - Study order
   - Revision strategy
   - Practice strategy
8. If creating a timetable, make it realistic.
9. Do not invent college-specific rules or deadlines.
10. If information is missing, clearly mention what the student should check.

Make the response student-friendly and practical.
"""

            with st.spinner(
                "🧠 College Assistant is preparing your response..."
            ):
                try:
                    answer = ask_gemini(prompt)

                    st.markdown(
                        '<div class="section-label">📖 YOUR RESPONSE</div>',
                        unsafe_allow_html=True
                    )

                    st.markdown(answer)

                    st.success(
                        "✅ Your college task is ready!"
                    )

                except Exception as e:

                    st.error(
                        "❌ Could not generate the response."
                    )

                    st.caption(
                        f"Error details: {e}"
                    )

        else:
            st.warning(
                "⚠️ Please describe what you need help with first."
            )

            # ==========================================
# MY GOALS
# ==========================================

elif option == "My Goals":

    st.header("🎯 My Goals")
    st.write(
        "Set your academic goals, track your progress and stay consistent."
    )

    st.markdown(
        '<div class="section-label">🎯 SET YOUR GOAL</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        goal_title = st.text_input(
            "🏆 Goal",
            placeholder="Example: Score 150+ in my next exam"
        )

        category = st.selectbox(
            "📚 Category",
            [
                "Academics",
                "Programming",
                "Projects",
                "Competitive Exams",
                "Career",
                "Personal Development"
            ]
        )

    with col2:
        target_date = st.date_input(
            "📅 Target date"
        )

        priority = st.selectbox(
            "🔥 Priority",
            [
                "Normal",
                "High",
                "Very High"
            ]
        )

    progress = st.slider(
        "📊 Current progress",
        min_value=0,
        max_value=100,
        value=0,
        step=5
    )

    goal_details = st.text_area(
        "📝 Goal details",
        placeholder=(
            "Example: I want to improve my Mathematics score "
            "and complete all important chapters."
        )
    )

    if st.button(
        "🚀 Create My Goal",
        use_container_width=True
    ):
        if goal_title.strip():

            goal = {
                "title": goal_title,
                "category": category,
                "target_date": str(target_date),
                "priority": priority,
                "progress": progress,
                "details": goal_details
            }

            st.session_state.goals.append(goal)

            st.success(
                "🎉 Goal created successfully!"
            )

    st.markdown(
        '<div class="section-label">📋 MY GOALS</div>',
        unsafe_allow_html=True
    )

    if st.session_state.goals:

        for i, goal in enumerate(
            st.session_state.goals
        ):

            st.markdown(
                f"""
                ### 🏆 {goal["title"]}

                **Category:** {goal["category"]}  
                **Target date:** {goal["target_date"]}  
                **Priority:** {goal["priority"]}  
                **Progress:** {goal["progress"]}%

                {goal["details"]}
                """
            )

            st.progress(
                goal["progress"] / 100
            )

            st.divider()

    else:
        st.info(
            "💡 You haven't created any goals yet. "
            "Create your first goal above!"
        )
    # ------------------------------------------
    # CREATE NEW GOAL
    # ------------------------------------------

    st.subheader("✨ Create a New Goal")

    goal = st.text_input(
        "What do you want to achieve?",
        placeholder="Example: Complete Python DSA"
    )

    target_date = st.date_input(
        "🎯 Target Date"
    )

    progress = st.slider(
        "📊 Current Progress",
        min_value=0,
        max_value=100,
        value=0,
        step=5
    )

    st.write("")

    if st.button("Save Goal 🎯"):

        if goal.strip():

            st.session_state.goals.append(
                {
                    "title": goal.strip(),
                    "target_date": target_date,
                    "progress": progress
                }
            )

            st.success("🎯 Goal saved successfully!")

        else:

            st.warning("Please enter a goal first.")


    # ------------------------------------------
    # SHOW SAVED GOALS
    # ------------------------------------------

    st.divider()

    st.subheader("📋 My Saved Goals")

    if st.session_state.goals:

        for index, saved_goal in enumerate(
            st.session_state.goals,
            start=1
        ):

            st.markdown(
                f"""
                <div class="glass-card">

                    <h3>
                        🎯 {index}. {saved_goal['title']}
                    </h3>

                    <p>
                        📅 Target Date:
                        {saved_goal['target_date']}
                    </p>

                    <p>
                        📊 Progress:
                        {saved_goal['progress']}%
                    </p>

                </div>
                """,
                unsafe_allow_html=True
            )

            st.progress(
                saved_goal["progress"] / 100
            )

            st.write("")

    else:

        st.info(
            "🌱 No goals yet. Create your first goal above!"
        )

  
# FOCUS ROOM
# ==========================================

elif option == "Focus Room":

    st.header("🎧 Focus Room")
    st.write(
        "Create a distraction-free study session and stay focused."
    )

    st.markdown(
        '<div class="section-label">⏱️ START A FOCUS SESSION</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        focus_subject = st.text_input(
            "📚 What are you studying?",
            placeholder="Example: Physics - Wave Optics"
        )

    with col2:
        focus_minutes = st.number_input(
            "⏰ Focus duration (minutes)",
            min_value=5,
            max_value=180,
            value=25,
            step=5
        )

    focus_goal = st.text_area(
        "🎯 What do you want to complete?",
        placeholder=(
            "Example: Complete 20 questions from Wave Optics."
        )
    )

    if st.button(
        "🚀 Start Focus Session",
        use_container_width=True
    ):
        if focus_subject.strip():

            st.session_state.focus_sessions += 1

            st.success(
                f"🔥 Focus Session #{st.session_state.focus_sessions} started!"
            )

            st.markdown(
                f"""
                ### 📚 {focus_subject}

                **Duration:** {focus_minutes} minutes

                **Today's target:**  
                {focus_goal if focus_goal.strip() else "Stay focused and complete your planned study session."}
                """
            )

            st.info(
                "📵 Put your phone away, close unnecessary tabs, "
                "and focus only on this task."
            )

            st.markdown(
                "### 🧠 Focus Rules"
            )

            st.markdown(
                """
                - 🎯 Work only on your selected task
                - 📵 Avoid unnecessary phone usage
                - 💧 Keep water nearby
                - 📝 Note down distractions instead of acting on them
                - ✅ Take a short break after the session
                """
            )

        else:
            st.warning(
                "⚠️ Please enter what you are studying first."
            )

    st.markdown(
        '<div class="section-label">📊 FOCUS PROGRESS</div>',
        unsafe_allow_html=True
    )

    st.metric(
        "🔥 Sessions Completed",
        st.session_state.focus_sessions
    )

    # ==========================================
# PROGRESS TRACKER
# ==========================================

elif option == "Progress Tracker":

    st.header("📈 Progress Tracker")

    st.write(
        "Track your study activity and see how you are progressing."
    )

    st.markdown(
        '<div class="section-label">YOUR PROGRESS</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "🔥 Focus Sessions",
            st.session_state.focus_sessions
        )

    with col2:
        st.metric(
            "📝 Quizzes",
            st.session_state.quizzes_completed
        )

    with col3:
        st.metric(
            "🎯 Goals",
            len(st.session_state.goals)
        )

    with col4:
        st.metric(
            "📚 Subjects",
            len(st.session_state.subjects)
        )

    st.divider()

    st.markdown(
        '<div class="section-label">OVERALL PERFORMANCE</div>',
        unsafe_allow_html=True
    )

    overall_progress = st.slider(
        "🚀 Overall Study Progress",
        min_value=0,
        max_value=100,
        value=35,
        step=5
    )

    st.progress(
        overall_progress / 100
    )

    st.caption(
        f"You have completed {overall_progress}% of your current study goals."
    )

    st.divider()

    st.subheader("📚 Study Activity")

    total_activity = (
        st.session_state.focus_sessions
        + st.session_state.quizzes_completed
        + len(st.session_state.goals)
    )

    if total_activity == 0:

        st.info(
            "🌱 Start using Smart Student Buddy and your activity "
            "will appear here."
        )

    elif total_activity < 5:

        st.success(
            "🌱 Good start! Keep building your study routine."
        )

    elif total_activity < 10:

        st.success(
            "🔥 You're building consistency. Keep going!"
        )

    else:

        st.success(
            "🚀 Great study activity! Keep maintaining your routine."
        )

    # ------------------------------------------
    # OVERVIEW
    # ------------------------------------------

    st.markdown(
        '<div class="section-label">YOUR PROGRESS</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "🔥 Study Streak",
            "0 Days"
        )

    with col2:
        st.metric(
            "⏱️ Study Hours",
            "0 hrs"
        )

    with col3:
        st.metric(
            "📝 Quizzes",
            st.session_state.quizzes_completed
        )

    with col4:
        st.metric(
            "🎯 Goals",
            len(st.session_state.goals)
        )

    st.divider()

    # ------------------------------------------
    # OVERALL PROGRESS
    # ------------------------------------------

    st.markdown(
        '<div class="section-label">OVERALL PERFORMANCE</div>',
        unsafe_allow_html=True
    )

    st.subheader("🚀 Overall Study Progress")

    overall_progress = st.slider(
        "Set your overall progress:",
        min_value=0,
        max_value=100,
        value=35,
        step=5
    )

    st.progress(overall_progress / 100)

    st.caption(
        f"You have completed {overall_progress}% of your current study goals."
    )

    st.divider()

    # ------------------------------------------
    # SUBJECT PROGRESS
    # ------------------------------------------

    st.markdown(
        '<div class="section-label">SUBJECT BREAKDOWN</div>',
        unsafe_allow_html=True
    )

    st.subheader("📚 Subject Progress")

    col1, col2 = st.columns(2)

    with col1:

        st.write("🐍 Python")

        python_progress = st.slider(
            "Python progress",
            0,
            100,
            60,
            5,
            key="python_progress"
        )

        st.progress(python_progress / 100)

        st.caption(f"{python_progress}% completed")

    with col2:

        st.write("☕ Java")

        java_progress = st.slider(
            "Java progress",
            0,
            100,
            45,
            5,
            key="java_progress"
        )

        st.progress(java_progress / 100)

        st.caption(f"{java_progress}% completed")

    col1, col2 = st.columns(2)

    with col1:

        st.write("🧠 Data Structures")

        dsa_progress = st.slider(
            "DSA progress",
            0,
            100,
            30,
            5,
            key="dsa_progress"
        )

        st.progress(dsa_progress / 100)

        st.caption(f"{dsa_progress}% completed")

    with col2:

        st.write("🤖 AI / ML")

        ai_progress = st.slider(
            "AI progress",
            0,
            100,
            25,
            5,
            key="ai_progress"
        )

        st.progress(ai_progress / 100)

        st.caption(f"{ai_progress}% completed")

    st.divider()

    # ------------------------------------------
    # MOTIVATION
    # ------------------------------------------

    st.markdown(
        '<div class="section-label">KEEP GOING</div>',
        unsafe_allow_html=True
    )

    st.subheader("💡 Your Progress Matters")

    st.info(
        "Small progress every day becomes a big achievement over time. "
        "Keep learning, keep practicing, and keep building."
    )
    # ==========================================
# SUBJECT HUB
# ==========================================

elif option == "Subject Hub":

    st.header("📚 Subject Hub")
    st.write(
        "Organize your subjects and keep track of what you are studying."
    )

    st.markdown(
        '<div class="section-label">➕ ADD A SUBJECT</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        subject_name = st.text_input(
            "📖 Subject name",
            placeholder="Example: Mathematics"
        )

    with col2:
        subject_level = st.selectbox(
            "🎯 Level",
            [
                "Beginner",
                "Intermediate",
                "Advanced"
            ]
        )

    subject_goal = st.text_area(
        "📝 What do you want to achieve?",
        placeholder="Example: Complete Calculus before the exam."
    )

    if st.button(
        "➕ Add Subject",
        use_container_width=True
    ):
        if subject_name.strip():

            st.session_state.subjects.append(
                {
                    "name": subject_name.strip(),
                    "level": subject_level,
                    "goal": subject_goal.strip()
                }
            )

            st.success(
                f"✅ {subject_name} added successfully!"
            )

        else:
            st.warning(
                "⚠️ Please enter a subject name."
            )

    st.markdown(
        '<div class="section-label">📚 MY SUBJECTS</div>',
        unsafe_allow_html=True
    )

    if st.session_state.subjects:

        for index, subject in enumerate(
            st.session_state.subjects,
            start=1
        ):

            if isinstance(subject, dict):
                name = subject.get("name", "Unknown Subject")
                level = subject.get("level", "Not specified")
                goal = subject.get("goal", "No goal added yet.")
            else:
                name = str(subject)
                level = "Not specified"
                goal = "No goal added yet."

            st.markdown(
                f"""
                ### 📖 {index}. {name}

                **Level:** {level}

                **Goal:** {goal}
                """
            )

            st.divider()

    else:
        st.info(
            "🌱 No subjects added yet. Add your first subject above!"
        )


# ==========================================
# FLASHCARDS
# ==========================================

elif option == "Flashcards":

    st.header("🗂️ Flashcards")
    st.write("Turn any topic into quick revision flashcards using AI.")

    st.markdown('<div class="section-label">CREATE FLASHCARDS</div>', unsafe_allow_html=True)

    topic = st.text_input(
        "📚 Enter your topic:",
        placeholder="Example: Java Inheritance"
    )

    number_of_cards = st.slider(
        "🗂️ Number of flashcards:",
        min_value=3,
        max_value=15,
        value=5
    )

    difficulty = st.selectbox(
        "🎯 Difficulty:",
        ["Easy", "Medium", "Hard"]
    )

    if st.button("Generate Flashcards 🧠"):

        if topic.strip():

            prompt = f"""
You are an AI study assistant.

Create {number_of_cards} useful flashcards for a college student.

Topic: {topic}
Difficulty: {difficulty}

For each flashcard provide:

CARD 1
Question:
Answer:
Explanation:

CARD 2
Question:
Answer:
Explanation:

Continue until all flashcards are generated.

Keep the answers concise and exam-friendly.
Use simple language.
Focus on important concepts, definitions, formulas, examples,
and common exam points where appropriate.
"""

            with st.spinner("Creating your flashcards..."):

                answer = ask_gemini(prompt)

            st.session_state.flashcard_decks += 1

            st.success(
                f"🧠 Flashcard deck #{st.session_state.flashcard_decks} created!"
            )

            st.divider()

            st.markdown(
                '<div class="section-label">YOUR REVISION DECK</div>',
                unsafe_allow_html=True
            )

            st.markdown(answer)

        else:

            st.warning("Please enter a topic first.")


# ==========================================
# ACHIEVEMENTS
# ==========================================

elif option == "Achievements":

    st.header("🏆 Achievements")
    st.write("Build your study journey and unlock milestones along the way.")

    first_session = st.session_state.focus_sessions >= 1
    first_goal = len(st.session_state.goals) >= 1
    first_quiz = st.session_state.quizzes_completed >= 1
    five_subjects = len(st.session_state.subjects) >= 5
    first_flashcards = st.session_state.flashcard_decks >= 1

    achievements = [
        ("🔥", "First Study Session", "Complete your first focused study session.", first_session),
        ("🎯", "First Goal", "Create your first academic goal.", first_goal),
        ("🧠", "Quiz Starter", "Generate your first practice quiz.", first_quiz),
        ("📚", "Knowledge Builder", "Add five different subjects.", five_subjects),
        ("🗂️", "Flashcard Master", "Create your first flashcard deck.", first_flashcards),
        ("🚀", "Consistency", "Maintain a 7-day study streak.", False)
    ]

    unlocked_count = sum(item[3] for item in achievements)

    st.markdown(
        '<div class="section-label">YOUR MILESTONES</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    for index, achievement in enumerate(achievements):

        icon, title, description, unlocked = achievement
        target_column = col1 if index % 2 == 0 else col2

        with target_column:

            if unlocked:

                st.markdown(
                    f"""
                    <div class="glass-card">
                        <div class="card-icon">{icon}</div>
                        <div class="card-title">{title} ✅</div>
                        <div class="card-text">{description}</div>
                        <br>
                        <div class="card-text">🟢 UNLOCKED</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            else:

                st.markdown(
                    f"""
                    <div class="glass-card">
                        <div class="card-icon">🔒</div>
                        <div class="card-title">{title}</div>
                        <div class="card-text">{description}</div>
                        <br>
                        <div class="card-text">🔒 LOCKED</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            st.write("")

    st.divider()

    st.markdown(
        '<div class="section-label">YOUR JOURNEY</div>',
        unsafe_allow_html=True
    )

    st.subheader("🌟 Keep Building")

    st.progress(unlocked_count / len(achievements))

    st.caption(
        f"{unlocked_count} of {len(achievements)} achievements currently unlocked."
    )

    st.info(
        "Every small study session contributes to your larger journey. "
        "Keep learning, practicing, and improving."
    )


# ==========================================
# EXAM COUNTDOWN
# ==========================================

elif option == "Exam Countdown":

    st.header("⏳ Exam Countdown")

    st.write(
        "Keep your upcoming exams visible and stay prepared."
    )

    st.markdown(
        '<div class="section-label">SET YOUR EXAM</div>',
        unsafe_allow_html=True
    )

    exam_name = st.text_input(
        "📚 Exam name:",
        placeholder="Example: Data Structures Mid-Sem"
    )

    exam_date = st.date_input(
        "📅 Exam date:"
    )

    if st.button("🚀 Start Countdown"):

        from datetime import date

        today = date.today()

        days_remaining = (exam_date - today).days

        if not exam_name.strip():

            st.warning(
                "Please enter your exam name."
            )

        elif days_remaining > 0:

            st.divider()

            st.markdown(
                f"""
                <div class="hero">

                    <div class="hero-title">
                        ⏳ {days_remaining}
                    </div>

                    <div class="hero-subtitle">
                        Days remaining
                    </div>

                    <div class="hero-tagline">
                        UNTIL {exam_name.upper()}
                    </div>

                </div>
                """,
                unsafe_allow_html=True
            )

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "📅 Exam Date",
                    str(exam_date)
                )

            with col2:

                st.metric(
                    "⏳ Days Left",
                    days_remaining
                )

            with col3:

                if days_remaining <= 7:
                    status = "⚠️ Final Week"
                elif days_remaining <= 30:
                    status = "🔥 Prepare"
                else:
                    status = "🌱 Start Early"

                st.metric(
                    "🎯 Status",
                    status
                )

            st.divider()

            st.subheader("📖 Preparation Reminder")

            if days_remaining <= 7:

                st.warning(
                    "Your exam is close. Focus on revision, "
                    "practice questions, and important topics."
                )

            elif days_remaining <= 30:

                st.info(
                    "You have time to prepare. Build a consistent "
                    "study routine and revise regularly."
                )

            else:

                st.success(
                    "You have plenty of preparation time. "
                    "Start early and build strong foundations."
                )

        elif days_remaining == 0:

            st.error(
                "🚨 Your exam is today! Stay calm and focus on your preparation."
            )

        else:

            st.warning(
                "That exam date has already passed. "
                "Choose a future exam date."
            )
            # ==========================================
# AI STUDY COACH
# ==========================================

elif option == "AI Study Coach":

    st.header("🤖 AI Study Coach")

    st.write(
        "Tell your AI coach what you're studying and get a practical study strategy."
    )

    st.markdown(
        '<div class="section-label">YOUR STUDY SITUATION</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        subject = st.text_input(
            "📚 What subject are you studying?",
            placeholder="Example: Data Structures"
        )

    with col2:

        topic = st.text_input(
            "🧠 What topic?",
            placeholder="Example: Trees"
        )

    col1, col2 = st.columns(2)

    with col1:

        available_time = st.slider(
            "⏱️ Available study time (hours)",
            min_value=1,
            max_value=12,
            value=2
        )

    with col2:

        confidence = st.slider(
            "📊 How confident are you?",
            min_value=0,
            max_value=100,
            value=50,
            step=10
        )

    exam_soon = st.selectbox(
        "📅 Is an exam coming soon?",
        [
            "No",
            "Yes — within 7 days",
            "Yes — within 30 days"
        ]
    )

    study_problem = st.text_area(
        "💬 What's your biggest study problem?",
        placeholder=(
            "Example: I understand the theory but "
            "I struggle to solve questions."
        )
    )

    if st.button("🚀 Ask My AI Coach"):

        if subject.strip() and topic.strip():

            prompt = f"""
You are an AI study coach helping a college student.

Create a practical study strategy based on the student's situation.

Subject: {subject}
Topic: {topic}
Available study time: {available_time} hours
Confidence level: {confidence}%
Exam situation: {exam_soon}
Study problem: {study_problem}

Give the student:

1. What to study first
2. A realistic study schedule for today
3. What concepts to focus on
4. What type of practice to do
5. A short revision strategy
6. Common mistakes to avoid
7. One small task to complete immediately
8. A short encouraging message

Keep the advice practical, simple, and exam-friendly.
Do not overwhelm the student with unnecessary information.
"""

            with st.spinner("Your AI coach is creating your strategy..."):

                answer = ask_gemini(prompt)

            st.divider()

            st.markdown(
                '<div class="section-label">YOUR PERSONAL STUDY STRATEGY</div>',
                unsafe_allow_html=True
            )

            st.subheader("🧠 AI Coach Response")

            st.markdown(answer)

        else:

            st.warning(
                "Please enter both a subject and topic."
            )
            # ==========================================
# MY RESOURCES
# ==========================================

elif option == "My Resources":

    st.header("📦 My Resources")

    st.write(
        "Keep your useful study links and learning resources organized."
    )

    st.markdown(
        '<div class="section-label">ADD A RESOURCE</div>',
        unsafe_allow_html=True
    )

    resource_name = st.text_input(
        "📚 Resource name:",
        placeholder="Example: Java DSA Practice"
    )

    resource_link = st.text_input(
        "🔗 Resource link:",
        placeholder="https://example.com"
    )

    resource_type = st.selectbox(
        "🏷️ Resource type:",
        [
            "Course",
            "Documentation",
            "Practice",
            "Video",
            "Website",
            "Reference",
            "Other"
        ]
    )

    resource_description = st.text_area(
        "📝 Description:",
        placeholder="What is this resource useful for?"
    )

    if st.button("➕ Add Resource"):

        if resource_name.strip() and resource_link.strip():

            st.session_state.resources.append(
                {
                    "name": resource_name.strip(),
                    "link": resource_link.strip(),
                    "type": resource_type,
                    "description": resource_description.strip()
                }
            )

            st.success(
                f"📦 {resource_name} added successfully!"
            )

        else:

            st.warning(
                "Please enter both a resource name and link."
            )

    if st.session_state.resources:

        st.divider()

        st.markdown(
            '<div class="section-label">SAVED RESOURCES</div>',
            unsafe_allow_html=True
        )

        for resource in st.session_state.resources:

            st.markdown(
                f"""
                <div class="glass-card">
                    <div class="card-icon">📚</div>
                    <div class="card-title">{resource['name']}</div>
                    <div class="card-text">Type: {resource['type']}</div>
                    <br>
                    <div class="card-text">{resource['description']}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.link_button(
                "🔗 Open Resource",
                resource["link"]
            )

            st.write("")

    st.divider()

    st.markdown(
        '<div class="section-label">RESOURCE IDEAS</div>',
        unsafe_allow_html=True
    )

    st.subheader("💡 What you can save here")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.info(
            """
            📖 **Learning**

            Courses, tutorials,
            documentation and guides.
            """
        )

    with col2:

        st.info(
            """
            💻 **Practice**

            Coding platforms,
            problem sets and quizzes.
            """
        )

    with col3:

        st.info(
            """
            🎥 **Media**

            Useful videos,
            lectures and references.
            """
        )
        # ==========================================
# SETTINGS
# ==========================================

elif option == "Settings":

    st.header("⚙️ Settings")

    st.write(
        "Customize your Smart Student Buddy experience."
    )

    # ------------------------------------------
    # STUDENT PROFILE
    # ------------------------------------------

    st.markdown(
        '<div class="section-label">STUDENT PROFILE</div>',
        unsafe_allow_html=True
    )

    st.subheader("👤 Your Profile")

    student_name = st.text_input(
        "Your name:",
        placeholder="Enter your name"
    )

    study_level = st.selectbox(
        "🎓 Study level:",
        [
            "First Year",
            "Second Year",
            "Third Year",
            "Fourth Year",
            "Other"
        ]
    )

    preferred_style = st.selectbox(
        "🧠 Preferred learning style:",
        [
            "Simple explanations",
            "Detailed explanations",
            "Examples first",
            "Exam-focused"
        ]
    )

    st.divider()

    # ------------------------------------------
    # STUDY PREFERENCES
    # ------------------------------------------

    st.markdown(
        '<div class="section-label">STUDY PREFERENCES</div>',
        unsafe_allow_html=True
    )

    st.subheader("📚 Study Preferences")

    daily_goal = st.slider(
        "⏱️ Daily study goal (hours):",
        min_value=1,
        max_value=12,
        value=2
    )

    reminder_enabled = st.toggle(
        "🔔 Enable study reminders",
        value=True
    )

    st.divider()

    # ------------------------------------------
    # APP PREFERENCES
    # ------------------------------------------

    st.markdown(
        '<div class="section-label">APP PREFERENCES</div>',
        unsafe_allow_html=True
    )

    st.subheader("🎨 App Preferences")

    compact_mode = st.toggle(
        "📱 Compact interface",
        value=False
    )

    animations = st.toggle(
        "✨ Enable visual effects",
        value=True
    )

    st.divider()

    # ------------------------------------------
    # SAVE SETTINGS
    # ------------------------------------------

    if st.button("💾 Save Settings"):

        st.success(
            "✅ Your settings have been saved for this session."
        )

        st.write(
            f"Welcome, {student_name if student_name.strip() else 'Student'}!"
        )

        st.caption(
            f"Daily study goal: {daily_goal} hour(s) • "
            f"Learning style: {preferred_style}"
        )

        if reminder_enabled:

            st.info(
                "🔔 Study reminders are enabled."
            )

        else:

            st.info(
                "🔕 Study reminders are disabled."
            )