from pypdf import PdfReader
from app.chains import get_llm
from app.prompts import RESUME_PARSE_PROMPT
from app.schemas import ResumeData
from langchain_core.prompts import PromptTemplate

def extract_text_from_pdf(pdf_path_or_file):
    """
    Extracts text from a PDF file path or a file-like object (e.g. Streamlit upload).
    """
    reader = PdfReader(pdf_path_or_file)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"
    return text

def parse_resume(resume_text: str) -> ResumeData:
    """
    Invokes Gemini via LangChain with_structured_output to parse resume text into ResumeData schema.
    """
    llm = get_llm()
    structured_llm = llm.with_structured_output(ResumeData)
    
    prompt_template = PromptTemplate.from_template(RESUME_PARSE_PROMPT)
    chain = prompt_template | structured_llm
    
    # Invoke the chain
    result = chain.invoke({"resume": resume_text})
    return result
