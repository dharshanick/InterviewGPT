# InterviewGPT 🤖

AI-Powered Technical Interview Coach built using Gemini, LangChain, Streamlit, and Pydantic Structured Outputs.

## Features
- **Resume PDF Upload**: Drag-and-drop resume uploading.
- **Resume Parsing with Gemini**: Automated profile parsing using structured schemas.
- **Structured JSON Extraction**: Accurate mapping of primary skills, experience summary, and projects.
- **Personalized Interview Question Generation**: Dynamic questions including 5 Technical, 3 Project, and 2 Behavioral questions.
- **AI-Powered Interview Evaluation**: Instant assessment on technical accuracy, completeness, and communication.
- **Performance Feedback Dashboard**: Detailed insights, progress timelines, strengths, weaknesses, and recommendations.
- **Interactive Streamlit UI**: Custom dark-themed premium layout.

## Tech Stack
- Python
- LangChain
- Gemini API (utilizing `gemini-2.5-flash`)
- Streamlit
- Pydantic
- PyPDF
- Plotly
- ReportLab

## Workflow
```
Resume Upload ➔ Resume Analysis ➔ Question Generation ➔ Mock Interview ➔ Answer Evaluation ➔ Performance Dashboard
```

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/dharshanick/InterviewGPT.git
   cd InterviewGPT
   ```

2. **Set up virtual environment**:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Streamlit application**:
   ```bash
   streamlit run frontend/streamlit_app.py
   ```

## Environment Variables

Create a `.env` file in the project root:
```env
GEMINI_API_KEY=your_api_key
```

## Demo

![Home](screenshots/home.png)
![Resume Analysis](screenshots/resume_analysis.png)
![Interview Questions](screenshots/questions.png)

## Future Improvements
- **ATS Resume Scoring**: Get percentage match and missing skills checklist for specific job descriptions.
- **Voice Interview Support**: Verbal question prompts and speech-to-text response evaluations.
- **PDF Report Generation**: Downloadable performance summaries for recruiters and candidates.
- **Advanced RAG Knowledge Base**: Inject custom question banks and tech notes.
