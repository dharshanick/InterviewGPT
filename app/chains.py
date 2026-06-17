import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from app.schemas import ResumeData, InterviewQuestions
from app.prompts import INTERVIEW_QUESTION_PROMPT

# Load environment variables from .env file
load_dotenv()

def get_llm(model_name="gemini-2.5-flash", temperature=0.0):
    """
    Initialize and return the Google GenAI Chat model.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    return ChatGoogleGenerativeAI(
        model=model_name,
        temperature=temperature,
        google_api_key=api_key
    )

def generate_questions(resume_data: ResumeData) -> InterviewQuestions:
    """
    Generate 10 structured interview questions based on the candidate's ResumeData.
    """
    llm = get_llm(temperature=0.7)  # Higher temperature for diverse questions
    structured_llm = llm.with_structured_output(InterviewQuestions)
    
    prompt_template = PromptTemplate.from_template(INTERVIEW_QUESTION_PROMPT)
    chain = prompt_template | structured_llm
    
    result = chain.invoke({
        "primary_skills": ", ".join(resume_data.primary_skills),
        "experience": resume_data.experience,
        "projects": ", ".join(resume_data.projects)
    })
    
    return result
