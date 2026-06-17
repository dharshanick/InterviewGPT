import streamlit as st
from app.schemas import InterviewQuestions

def init_session_state():
    """
    Initialize all state variables needed for the interview flow.
    """
    if "parsed_data" not in st.session_state:
        st.session_state.parsed_data = None
    if "interview_started" not in st.session_state:
        st.session_state.interview_started = False
    if "interview_completed" not in st.session_state:
        st.session_state.interview_completed = False
    if "questions" not in st.session_state:
        st.session_state.questions = []  # List of {"question": str, "category": str}
    if "current_question_idx" not in st.session_state:
        st.session_state.current_question_idx = 0
    if "answers" not in st.session_state:
        st.session_state.answers = {}    # Dict mapping idx -> answer_text
    if "evaluations" not in st.session_state:
        st.session_state.evaluations = {}  # Dict mapping idx -> EvaluationResult

def start_interview(questions_obj: InterviewQuestions):
    """
    Flatten the InterviewQuestions Pydantic object into a sequence of questions
    and mark the interview as started.
    """
    flat_questions = []
    
    # 5 Technical
    for q in questions_obj.technical:
        flat_questions.append({"question": q, "category": "Technical"})
        
    # 3 Project
    for q in questions_obj.project:
        flat_questions.append({"question": q, "category": "Project"})
        
    # 2 Behavioral
    for q in questions_obj.behavioral:
        flat_questions.append({"question": q, "category": "Behavioral"})
        
    st.session_state.questions = flat_questions
    st.session_state.current_question_idx = 0
    st.session_state.answers = {}
    st.session_state.evaluations = {}
    st.session_state.interview_started = True
    st.session_state.interview_completed = False

def reset_interview():
    """
    Reset the interview state, keeping the parsed resume data so the user
    can start a new interview simulation immediately.
    """
    st.session_state.interview_started = False
    st.session_state.interview_completed = False
    st.session_state.questions = []
    st.session_state.current_question_idx = 0
    st.session_state.answers = {}
    st.session_state.evaluations = {}
