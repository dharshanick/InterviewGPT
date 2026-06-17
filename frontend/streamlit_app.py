import streamlit as st
import sys
import os
import pandas as pd
import plotly.express as px

# Add root directory to python path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.resume_parser import extract_text_from_pdf, parse_resume
from app.chains import generate_questions
from app.evaluator import evaluate_answer
from app.session_manager import init_session_state, start_interview, reset_interview

# Set page configuration with a premium look
st.set_page_config(
    page_title="InterviewGPT - AI Interviewer",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state variables
init_session_state()

# Custom premium CSS styling (Dark mode enhancement, clean cards, glows)
st.markdown("""
<style>
    /* Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&family=Space+Grotesk:wght@400;500;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif;
    }
    
    /* Title Styling */
    .app-title {
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 700;
        background: linear-gradient(90deg, #00C9FF 0%, #92FE9D 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem;
        margin-bottom: 5px;
    }
    .app-subtitle {
        font-size: 1.1rem;
        color: #A0AEC0;
        margin-bottom: 25px;
    }
    
    /* Premium Cards */
    .premium-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 20px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.2);
        backdrop-filter: blur(12px);
    }
    .card-title {
        font-family: 'Space Grotesk', sans-serif;
        color: #92FE9D;
        font-size: 1.3rem;
        font-weight: 600;
        margin-bottom: 15px;
        border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        padding-bottom: 8px;
    }
    
    /* Skill Badge */
    .skill-badge {
        display: inline-block;
        background: rgba(0, 201, 255, 0.1);
        color: #00C9FF;
        border: 1px solid rgba(0, 201, 255, 0.3);
        border-radius: 20px;
        padding: 5px 14px;
        margin: 4px;
        font-size: 0.9rem;
        font-weight: 500;
        transition: all 0.3s ease;
    }
    .skill-badge:hover {
        background: rgba(0, 201, 255, 0.25);
        border-color: #00C9FF;
        transform: translateY(-2px);
    }
    
    /* Category Badges */
    .category-badge-tech {
        display: inline-block;
        background: rgba(0, 201, 255, 0.1);
        color: #00C9FF;
        border: 1px solid rgba(0, 201, 255, 0.3);
        border-radius: 6px;
        padding: 2px 10px;
        font-weight: 600;
        font-size: 0.85rem;
        margin-bottom: 10px;
    }
    .category-badge-proj {
        display: inline-block;
        background: rgba(146, 254, 157, 0.1);
        color: #92FE9D;
        border: 1px solid rgba(146, 254, 157, 0.3);
        border-radius: 6px;
        padding: 2px 10px;
        font-weight: 600;
        font-size: 0.85rem;
        margin-bottom: 10px;
    }
    .category-badge-beh {
        display: inline-block;
        background: rgba(219, 112, 147, 0.1);
        color: #DB7093;
        border: 1px solid rgba(219, 112, 147, 0.3);
        border-radius: 6px;
        padding: 2px 10px;
        font-weight: 600;
        font-size: 0.85rem;
        margin-bottom: 10px;
    }
    
    /* Project Item */
    .project-item {
        background: rgba(255, 255, 255, 0.015);
        border-left: 3px solid #92FE9D;
        padding: 12px 16px;
        margin-bottom: 10px;
        border-radius: 0 8px 8px 0;
    }
    
    /* Info Box */
    .info-label {
        font-weight: 600;
        color: #00C9FF;
    }
    
    /* Question Styling */
    .question-block {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.5rem;
        font-weight: 500;
        line-height: 1.4;
        margin-bottom: 20px;
        color: #FFFFFF;
    }
    
    /* Score display */
    .score-circle {
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 50%;
        width: 100px;
        height: 100px;
        font-size: 2rem;
        font-weight: 700;
        font-family: 'Space Grotesk', sans-serif;
        margin: 0 auto 15px auto;
    }
    .score-high {
        background: rgba(146, 254, 157, 0.1);
        color: #92FE9D;
        border: 3px solid #92FE9D;
    }
    .score-mid {
        background: rgba(255, 165, 0, 0.1);
        color: #FFA500;
        border: 3px solid #FFA500;
    }
    .score-low {
        background: rgba(255, 99, 71, 0.1);
        color: #FF6347;
        border: 3px solid #FF6347;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar configuration
st.sidebar.image("https://img.icons8.com/nolan/128/bot.png", width=80)
st.sidebar.markdown("<h2 style='font-family:Space Grotesk;'>InterviewGPT</h2>", unsafe_allow_html=True)

# API Key handling
api_key = os.getenv("GEMINI_API_KEY")
is_api_configured = api_key and api_key != "your_api_key_here"

if not is_api_configured:
    st.sidebar.warning("⚠️ GEMINI_API_KEY is not configured in .env.")
    api_key_input = st.sidebar.text_input("Enter Gemini API Key", type="password")
    if api_key_input:
        os.environ["GEMINI_API_KEY"] = api_key_input
        is_api_configured = True
        st.sidebar.success("🔑 API Key configured for session!")
else:
    st.sidebar.success("✅ GEMINI_API_KEY loaded")

# Add Reset/Restart buttons to sidebar if interview in progress
if st.session_state.interview_started or st.session_state.interview_completed:
    st.sidebar.markdown("---")
    if st.sidebar.button("🔄 Reset / Start New Interview", use_container_width=True):
        reset_interview()
        st.rerun()

st.sidebar.markdown("---")
st.sidebar.info(
    "**Core Features Active**\n\n"
    "1. **Resume Analysis**: Extract primary skills and projects.\n"
    "2. **Question Generation**: 5 Tech, 3 Project, 2 Behavioral.\n"
    "3. **Interactive Simulation**: Step-by-step interview panels.\n"
    "4. **LLM Evaluation**: Accurate grading & recommendations."
)

# Main Application Layout
st.markdown("<div class='app-title'>InterviewGPT</div>", unsafe_allow_html=True)
st.markdown("<div class='app-subtitle'>AI-Powered Mock Interview Platform</div>", unsafe_allow_html=True)

# ================= STATE C: INTERVIEW COMPLETED (DASHBOARD) =================
if st.session_state.interview_completed:
    st.markdown("## 📊 Interview Feedback Dashboard")
    
    # Calculate performance metrics
    evals = st.session_state.evaluations
    total_q = len(st.session_state.questions)
    avg_score = sum(evals[i].score for i in range(total_q)) / total_q
    
    # Overall summary metric cards
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col1:
        st.markdown("<div class='premium-card' style='text-align: center;'>", unsafe_allow_html=True)
        st.markdown("<div class='card-title'>Overall Score</div>", unsafe_allow_html=True)
        
        # Color circle depending on average score
        if avg_score >= 7.5:
            score_class = "score-high"
        elif avg_score >= 5.0:
            score_class = "score-mid"
        else:
            score_class = "score-low"
            
        st.markdown(f"<div class='score-circle {score_class}'>{avg_score:.1f}</div>", unsafe_allow_html=True)
        st.markdown(f"<p style='color: #A0AEC0;'>Average out of 10</p>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col2:
        st.markdown("<div class='premium-card' style='height: 100%;'>", unsafe_allow_html=True)
        st.markdown("<div class='card-title'>📈 Performance Timeline</div>", unsafe_allow_html=True)
        
        # Build score progress chart
        scores = [evals[i].score for i in range(total_q)]
        categories = [st.session_state.questions[i]["category"] for i in range(total_q)]
        df = pd.DataFrame({
            "Question": [f"Q{i+1}" for i in range(total_q)],
            "Score": scores,
            "Category": categories
        })
        
        fig = px.line(
            df,
            x="Question",
            y="Score",
            color="Category",
            markers=True,
            range_y=[0, 10],
            color_discrete_map={"Technical": "#00C9FF", "Project": "#92FE9D", "Behavioral": "#DB7093"}
        )
        fig.update_layout(
            template="plotly_dark",
            margin=dict(l=20, r=20, t=10, b=20),
            height=160,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)'
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col3:
        st.markdown("<div class='premium-card' style='height: 100%; text-align: center;'>", unsafe_allow_html=True)
        st.markdown("<div class='card-title'>Interview Verdict</div>", unsafe_allow_html=True)
        if avg_score >= 8.0:
            st.markdown("<h3 style='color: #92FE9D;'>STRONG HIRE</h3>", unsafe_allow_html=True)
            st.markdown("<p style='font-size: 0.9rem; color: #A0AEC0;'>Exemplary domain knowledge and clear communication.</p>", unsafe_allow_html=True)
        elif avg_score >= 6.5:
            st.markdown("<h3 style='color: #00C9FF;'>HIRE (LEANING)</h3>", unsafe_allow_html=True)
            st.markdown("<p style='font-size: 0.9rem; color: #A0AEC0;'>Solid technical skills, with minor suggestions for completeness.</p>", unsafe_allow_html=True)
        elif avg_score >= 4.5:
            st.markdown("<h3 style='color: #FFA500;'>NO HIRE (LEANING)</h3>", unsafe_allow_html=True)
            st.markdown("<p style='font-size: 0.9rem; color: #A0AEC0;'>Good effort, but notable gaps in completeness and detail.</p>", unsafe_allow_html=True)
        else:
            st.markdown("<h3 style='color: #FF6347;'>STRONG NO HIRE</h3>", unsafe_allow_html=True)
            st.markdown("<p style='font-size: 0.9rem; color: #A0AEC0;'>Substantial technical accuracy and completeness gaps.</p>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    # Detailed Accordions
    st.markdown("### 💬 Detailed Evaluation Breakdown")
    for i in range(total_q):
        q = st.session_state.questions[i]
        ans = st.session_state.answers[i]
        evaluation = evals[i]
        
        category = q["category"]
        if category == "Technical":
            badge_html = f"<span class='category-badge-tech'>{category}</span>"
        elif category == "Project":
            badge_html = f"<span class='category-badge-proj'>{category}</span>"
        else:
            badge_html = f"<span class='category-badge-beh'>{category}</span>"
            
        header = f"Q{i+1}: {q['question'][:80]}... — Score: {evaluation.score}/10"
        
        with st.expander(header):
            st.markdown(f"**Question Type:** {badge_html}", unsafe_allow_html=True)
            st.markdown(f"**Question:**\n*{q['question']}*")
            st.markdown(f"**Your Answer:**\n\"{ans}\"")
            st.markdown("---")
            
            c1, c2 = st.columns(2)
            with c1:
                st.markdown("<p style='color:#92FE9D; font-weight:600;'>➕ Strengths</p>", unsafe_allow_html=True)
                for strength in evaluation.strengths:
                    st.markdown(f"- {strength}")
                    
                st.markdown("<p style='color:#FF6347; font-weight:600; margin-top:10px;'>⚠️ Areas of Weakness</p>", unsafe_allow_html=True)
                if evaluation.weaknesses:
                    for gap in evaluation.weaknesses:
                        st.markdown(f"- {gap}")
                else:
                    st.write("*No notable weaknesses found.*")
                    
            with c2:
                st.markdown("<p style='color:#00C9FF; font-weight:600;'>💡 Actionable Improvement Suggestions</p>", unsafe_allow_html=True)
                for suggestion in evaluation.suggestions:
                    st.markdown(f"- {suggestion}")
                    
    # Actions
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔄 Try Another Interview", type="primary", use_container_width=True):
        reset_interview()
        st.rerun()

# ================= STATE B: ACTIVE MOCK INTERVIEW CHAT =================
elif st.session_state.interview_started:
    idx = st.session_state.current_question_idx
    total_q = len(st.session_state.questions)
    current_q = st.session_state.questions[idx]
    
    st.markdown(f"### 🤖 Interview Session in Progress")
    
    # Progress indicator
    progress_val = float(idx) / float(total_q)
    st.progress(progress_val, text=f"Question {idx+1} of {total_q}")
    
    # Layout of the question card
    st.markdown("<div class='premium-card'>", unsafe_allow_html=True)
    category = current_q["category"]
    
    if category == "Technical":
        st.markdown(f"<span class='category-badge-tech'>{category} Question</span>", unsafe_allow_html=True)
    elif category == "Project":
        st.markdown(f"<span class='category-badge-proj'>{category} Question</span>", unsafe_allow_html=True)
    else:
        st.markdown(f"<span class='category-badge-beh'>{category} Question</span>", unsafe_allow_html=True)
        
    st.markdown(f"<div class='question-block'>{current_q['question']}</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)
    
    # User response input field
    answer_placeholder = "Type your comprehensive answer here... Try to be specific, clear, and structured."
    user_answer = st.text_area("Your Response", value="", placeholder=answer_placeholder, key=f"ans_input_{idx}", height=250)
    
    col1, col2 = st.columns([4, 1])
    with col2:
        btn_label = "Submit & Proceed ➡️" if idx < total_q - 1 else "Submit & Finish 🎓"
        submit_button = st.button(btn_label, type="primary", use_container_width=True)
        
    if submit_button:
        if not user_answer.strip():
            st.error("Please type your response before submitting!")
        elif not is_api_configured:
            st.error("Gemini API Key is not set! Please check your sidebar configuration.")
        else:
            with st.spinner("Analyzing accuracy, completeness, and communication..."):
                try:
                    # Run Evaluation
                    eval_result = evaluate_answer(current_q["question"], user_answer)
                    
                    # Store answers and evaluations
                    st.session_state.answers[idx] = user_answer
                    st.session_state.evaluations[idx] = eval_result
                    
                    # Advance state
                    next_idx = idx + 1
                    st.session_state.current_question_idx = next_idx
                    
                    if next_idx >= total_q:
                        st.session_state.interview_completed = True
                        st.session_state.interview_started = False
                        
                    st.rerun()
                except Exception as e:
                    st.error(f"Error evaluating answer: {e}")

# ================= STATE A: RESUME UPLOAD & ANALYSIS =================
else:
    uploaded_file = st.file_uploader(
        "Upload your Resume (PDF)",
        type=["pdf"],
        help="Upload your resume in PDF format to start the interview simulation."
    )
    
    if uploaded_file:
        # Checkpoint 1: Verify PDF upload
        st.write(uploaded_file.name)
        
        # Use columns to lay out the operations
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.markdown("<div class='premium-card'>", unsafe_allow_html=True)
            st.markdown("<div class='card-title'>📄 PDF File Info</div>", unsafe_allow_html=True)
            st.markdown(f"<p><span class='info-label'>Filename:</span> {uploaded_file.name}</p>", unsafe_allow_html=True)
            st.markdown(f"<p><span class='info-label'>Size:</span> {uploaded_file.size / 1024:.2f} KB</p>", unsafe_allow_html=True)
            
            # Text extraction
            with st.spinner("Extracting text from PDF..."):
                try:
                    raw_text = extract_text_from_pdf(uploaded_file)
                    st.success("✅ Text extracted successfully!")
                    
                    # Checkpoint 2: Verify text extraction
                    st.text_area("Extracted Text", raw_text[:3000], height=200)
                    
                    # Show preview of raw text
                    with st.expander("🔍 View Extracted Text Preview"):
                        st.text(raw_text[:1000] + "\n... [truncated] ...")
                except Exception as e:
                    st.error(f"Failed to extract text: {e}")
                    raw_text = None
            st.markdown("</div>", unsafe_allow_html=True)
            
        with col2:
            if raw_text:
                st.markdown("<div class='premium-card'>", unsafe_allow_html=True)
                st.markdown("<div class='card-title'>🤖 Gemini Parsing Engine</div>", unsafe_allow_html=True)
                
                if not is_api_configured:
                    st.warning("Please configure your Gemini API Key in the sidebar to run the extraction.")
                else:
                    parse_button = st.button("🚀 Parse Resume Details with Gemini", type="primary", use_container_width=True)
                    
                    if parse_button or st.session_state.parsed_data is not None:
                        if parse_button:
                            with st.spinner("Analyzing resume structure and extracting profile details..."):
                                try:
                                    parsed_data = parse_resume(raw_text)
                                    st.session_state.parsed_data = parsed_data
                                except Exception as e:
                                    st.error(f"Gemini Extraction Error: {e}")
                        
                        if st.session_state.parsed_data is not None:
                            data = st.session_state.parsed_data
                            st.success("✅ Extraction completed!")
                            
                            # Checkpoint 3: Verify Gemini structured output
                            st.markdown("<b>Structured JSON Output:</b>", unsafe_allow_html=True)
                            st.json(data.model_dump())
                            
                            st.markdown("---")
                            # Layout the parsed results elegantly
                            st.markdown(f"### Name: **{data.name}**")
                            
                            st.markdown("<br><b>💼 Experience Summary:</b>", unsafe_allow_html=True)
                            st.info(data.experience)
                            
                            # Skills
                            st.markdown("<b>🛠️ Core Technical Skills (Primary):</b>", unsafe_allow_html=True)
                            skills_html = "".join([f"<span class='skill-badge'>{skill}</span>" for skill in data.primary_skills])
                            st.markdown(f"<div style='margin-bottom: 15px;'>{skills_html}</div>", unsafe_allow_html=True)
                            
                            # Projects
                            st.markdown("<b>📂 Highlighted Projects:</b>", unsafe_allow_html=True)
                            for project in data.projects:
                                st.markdown(f"<div class='project-item'>{project}</div>", unsafe_allow_html=True)
                                
                            # Begin Interview Button
                            st.markdown("---")
                            if st.button("🚀 Start Interview Simulation", type="secondary", use_container_width=True):
                                with st.spinner("Generating 10 personalized questions (5 Tech, 3 Project, 2 Behavioral)..."):
                                    try:
                                        generated_qs = generate_questions(data)
                                        start_interview(generated_qs)
                                        st.rerun()
                                    except Exception as e:
                                        st.error(f"Question Generation Error: {e}")
                st.markdown("</div>", unsafe_allow_html=True)
    else:
        # Showcase screen when no file is uploaded
        st.markdown("<div class='premium-card'>", unsafe_allow_html=True)
        st.markdown("<div class='card-title'>🤖 How it Works</div>", unsafe_allow_html=True)
        st.markdown(
            "1. **Upload Resume**: Upload your technical resume in PDF format.<br>"
            "2. **AI Analysis**: Gemini parses your primary skills, experience, and projects with strict schemas.<br>"
            "3. **Interview Generation**: The model generates 10 tailored technical, project, and behavioral questions.<br>"
            "4. **Interactive Mock Session**: Answer questions one by one and submit your responses.<br>"
            "5. **Panel Evaluation**: Receive detailed feedback, strengths, weaknesses, and a dynamic score breakdown dashboard.<br>",
            unsafe_allow_html=True
        )
        st.markdown("</div>", unsafe_allow_html=True)
