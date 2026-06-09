import streamlit as st
import random
from datetime import datetime, timedelta

# -------------------------
# Initialize Session State
# -------------------------
if "page" not in st.session_state:
    st.session_state.page = "welcome"

if "score" not in st.session_state:
    st.session_state.score = 0

if "current_q" not in st.session_state:
    st.session_state.current_q = 0

if "answers" not in st.session_state:
    st.session_state.answers = {}

if "quiz_start_time" not in st.session_state:
    st.session_state.quiz_start_time = None


# -------------------------
# Question Bank (30 Questions)
# -------------------------
questions = [
    {"question": "Which son of Ravana was killed by Lakshmana in battle?",
     "options": ["Indrajit (Meghnad)", "Akshayakumara", "Atikaya", "Prahasta"],
     "answer": "Indrajit (Meghnad)"},
    {"question": "Who disguised himself as a golden deer to lure Sita?",
     "options": ["Maricha", "Subahu", "Tataka", "Kabandha"],
     "answer": "Maricha"},
    {"question": "Which river did Lord Ram cross first during his exile?",
     "options": ["Ganga", "Yamuna", "Sarayu", "Godavari"],
     "answer": "Ganga"},
    {"question": "Who was the mother of Ravana?",
     "options": ["Kaikesi", "Mandodari", "Sumali’s daughter", "Simhika"],
     "answer": "Kaikesi"},
    {"question": "Which brother of Ravana was a devotee of Lord Vishnu?",
     "options": ["Vibhishana", "Kumbhakarna", "Ahiravana", "Indrajit"],
     "answer": "Vibhishana"},
    {"question": "What was the name of the forest where Ram met Shabari?",
     "options": ["Dandakaranya", "Chitrakoot", "Panchavati", "Kishkindha"],
     "answer": "Dandakaranya"},
    {"question": "Who gave the Chudamani (jewel) to Hanuman as proof of meeting Sita?",
     "options": ["Mandodari", "Trijata", "Sita", "Kaikesi"],
     "answer": "Sita"},
    {"question": "Which weapon did Lord Ram use to kill Ravana?",
     "options": ["Brahmastra", "Vaishnavastra", "Pashupatastra", "Indrastra"],
     "answer": "Brahmastra"},
    {"question": "Who was the commander-in-chief of Ravana’s army?",
     "options": ["Prahasta", "Indrajit", "Akshayakumara", "Atikaya"],
     "answer": "Prahasta"},
    {"question": "Which sage cursed Ahalya to become a stone?",
     "options": ["Gautama", "Vishvamitra", "Vashisht", "Agastya"],
     "answer": "Gautama"},
    {"question": "What was the name of the mountain Hanuman carried to Lanka?",
     "options": ["Dronagiri", "Mandhara", "Kailash", "Vindhya"],
     "answer": "Dronagiri"},
    {"question": "Who was the king of Kishkindha before Sugriva?",
     "options": ["Vali", "Angad", "Jambavan", "Hanuman"],
     "answer": "Vali"},
    {"question": "Which demon tried to swallow Hanuman during his flight to Lanka?",
     "options": ["Surasa", "Simhika", "Maricha", "Kabandha"],
     "answer": "Simhika"},
    {"question": "Who was the charioteer of Indrajit during the war?",
     "options": ["Matali", "Sumali", "Jambavan", "None (he drove himself)"],
     "answer": "None (he drove himself)"},
    {"question": "Which son of Bharata ruled after Lord Ram’s departure?",
     "options": ["Taksha", "Pushkala", "Lava", "Kusha"],
     "answer": "Taksha"},
    {"question": "Which sage narrated the Ramayan to Lava and Kusha?",
     "options": ["Valmiki", "Vashisht", "Agastya", "Narada"],
     "answer": "Valmiki"},
    {"question": "What was the name of Ravana’s brother who ruled Patala?",
     "options": ["Ahiravana", "Kumbhakarna", "Vibhishana", "Prahasta"],
     "answer": "Ahiravana"},
    {"question": "Which boon did Kumbhakarna originally intend to ask before being tricked?",
     "options": ["Indrasana (seat of Indra)", "Nidrasana (sleep)", "Immortality", "Invincibility"],
     "answer": "Indrasana (seat of Indra)"},
    {"question": "Who was the mother of Lava and Kusha?",
     "options": ["Sita", "Mandodari", "Kaushalya", "Kaikeyi"],
     "answer": "Sita"},
    {"question": "Which bird was the elder brother of Jatayu?",
     "options": ["Sampati", "Garuda", "Aruna", "Takshaka"],
     "answer": "Sampati"},
    {"question": "Which sage helped Ram perform the Ashwamedha Yajna?",
     "options": ["Vashisht", "Valmiki", "Agastya", "Narada"],
     "answer": "Vashisht"},
    {"question": "Who was the mother of Bharata?",
     "options": ["Kaikeyi", "Kaushalya", "Sumitra", "Mandodari"],
     "answer": "Kaikeyi"},
    {"question": "Which demoness tried to kill infant Hanuman?",
     "options": ["Putana", "Simhika", "Surasa", "Tataka"],
     "answer": "Putana"},
    {"question": "Which son of Ravana was killed by Angad?",
     "options": ["Atikaya", "Akshayakumara", "Indrajit", "Prahasta"],
     "answer": "Atikaya"},
    {"question": "Which sage gave the bow to King Janaka for Sita’s swayamvar?",
     "options": ["Parashurama", "Shiva", "Vishwamitra", "Agastya"],
     "answer": "Shiva"},
    {"question": "Who was the wife of Vali?",
     "options": ["Tara", "Mandodari", "Trijata", "Kaikeyi"],
     "answer": "Tara"},
    {"question": "Which son of Ravana was killed by Hanuman?",
     "options": ["Akshayakumara", "Indrajit", "Atikaya", "Prahasta"],
     "answer": "Akshayakumara"},
    {"question": "Which sage gave Ram the knowledge of celestial weapons?",
     "options": ["Vishwamitra", "Vashisht", "Agastya", "Narada"],
     "answer": "Vishwamitra"},
    {"question": "Which demoness helped Sita in Lanka?",
     "options": ["Trijata", "Simhika", "Surasa", "Mandodari"],
     "answer": "Trijata"}
]

# Shuffle options once
for q in questions:
    random.shuffle(q["options"])


# -------------------------
# Timer (15 minutes)
# -------------------------
QUIZ_DURATION = 15  # minutes

def show_timer():
    elapsed = datetime.now() - st.session_state.quiz_start_time
    remaining = timedelta(minutes=QUIZ_DURATION) - elapsed

    if remaining.total_seconds() <= 0:
        st.session_state.page = "result"
        st.rerun()

    minutes, seconds = divmod(int(remaining.total_seconds()), 60)
    st.warning(f"⏳ Time left: {minutes:02d}:{seconds:02d}")


# -------------------------
# WELCOME SCREEN
# -------------------------
if st.session_state.page == "welcome":
    st.title("🕉️ Ramayan Quiz")
    st.write("Welcome to the Ramayan Quiz!")

    if st.button("Start Quiz"):
        st.session_state.page = "quiz"
        st.session_state.current_q = 0
        st.session_state.score = 0
        st.session_state.answers = {}
        st.session_state.quiz_start_time = datetime.now()
        st.rerun()


# -------------------------
# QUIZ SCREEN
# -------------------------
elif st.session_state.page == "quiz":
    show_timer()

    q_index = st.session_state.current_q

    if q_index >= len(questions):
        st.session_state.page = "review"
        st.rerun()

    question = questions[q_index]

    st.title(f"Question {q_index+1}")
    st.subheader(question["question"])

    choice = st.radio(
        "Choose your answer:",
        question["options"],
        key=f"q{q_index}",
        index=question["options"].index(st.session_state.answers.get(q_index, question["options"][0]))
        if q_index in st.session_state.answers else 0
    )

    if st.button("Next"):
        st.session_state.answers[q_index] = choice
        st.session_state.current_q += 1
        st.rerun()

    if q_index > 0:
        if st.button("Previous"):
            st.session_state.answers[q_index] = choice
            st.session_state.current_q -= 1
            st.rerun()


# -------------------------
# REVIEW SCREEN (Adjust Answers)
# -------------------------
elif st.session_state.page == "review":
    show_timer()

    st.title("🔍 Review Your Answers")

    for i, q in enumerate(questions):
        st.write(f"**Q{i+1}: {q['question']}**")
        st.radio(
            "Your answer:",
            q["options"],
            key=f"review_q{i}",
            index=q["options"].index(st.session_state.answers.get(i, q["options"][0]))
        )

    if st.button("Submit Quiz"):
        score = 0
        for i, q in enumerate(questions):
            if st.session_state[f"review_q{i}"] == q["answer"]:
                score += 1
        st.session_state.score = score
        st.session_state.page = "result"
        st.rerun()


# -------------------------
# RESULT SCREEN
# -------------------------
elif st.session_state.page == "result":
    st.title("🏆 Result")
    st.write(f"Final Score: {st.session_state.score} / {len(questions)}")
    st.success("Quiz Completed Successfully!")
     # Show correct answers
    st.subheader("✅ Correct Answers")
    for i, q in enumerate(questions):
        st.write(f"Q{i+1}: {q['question']}")
        st.write(f"Correct Answer: {q['answer']}")
        st.write("---")