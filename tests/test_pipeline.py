import sys
import os

# Add root directory to python path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.resume_parser import extract_text_from_pdf, parse_resume
from app.chains import generate_questions
from app.evaluator import evaluate_answer
from app.schemas import ResumeData, InterviewQuestions, EvaluationResult

def test_full_pipeline():
    pdf_path = "resume.pdf"
    if os.path.exists(pdf_path):
        print(f"Found {pdf_path}. Testing text extraction...")
        try:
            text = extract_text_from_pdf(pdf_path)
            print(f"Success: Extracted {len(text)} characters.")
            
            # Check for API key
            api_key = os.getenv("GEMINI_API_KEY")
            if api_key and api_key != "your_api_key_here":
                print("GEMINI_API_KEY is configured. Running pipeline test...")
                
                # 1. Parse Resume
                print("\n[Step 1/3] Parsing resume...")
                resume_data = parse_resume(text)
                print("Parsed Result:")
                print(f"  Name: {resume_data.name}")
                print(f"  Primary Skills (Top 5-10): {resume_data.primary_skills}")
                print(f"  Experience: {resume_data.experience}")
                print(f"  Projects: {resume_data.projects}")
                assert isinstance(resume_data, ResumeData)
                assert len(resume_data.primary_skills) > 0
                
                # 2. Generate Questions
                print("\n[Step 2/3] Generating questions...")
                questions = generate_questions(resume_data)
                print(f"Generated Questions Count: Technical ({len(questions.technical)}), Project ({len(questions.project)}), Behavioral ({len(questions.behavioral)})")
                print("Technical Questions Preview:")
                for q in questions.technical[:2]:
                    print(f"  - {q}")
                assert isinstance(questions, InterviewQuestions)
                assert len(questions.technical) == 5
                assert len(questions.project) == 3
                assert len(questions.behavioral) == 2
                
                # 3. Evaluate Mock Answer
                print("\n[Step 3/3] Evaluating mock answer...")
                test_q = questions.technical[0]
                test_a = "RAG stands for Retrieval-Augmented Generation. It improves LLMs by retrieving relevant documents from a vector store based on query embeddings and appending them to the model's context window."
                print(f"Question: {test_q}")
                print(f"Mock Answer: {test_a}")
                evaluation = evaluate_answer(test_q, test_a)
                print("Evaluation Result:")
                print(f"  Score: {evaluation.score}/10")
                print(f"  Strengths: {evaluation.strengths}")
                print(f"  Weaknesses: {evaluation.weaknesses}")
                print(f"  Suggestions: {evaluation.suggestions}")
                assert isinstance(evaluation, EvaluationResult)
                assert 0 <= evaluation.score <= 10
                
                print("\n[SUCCESS] Full pipeline integration (Parse -> Generate -> Evaluate) works successfully!")
            else:
                print("[WARNING] GEMINI_API_KEY is not set. Skipping API integration tests.")
        except Exception as e:
            print(f"[ERROR] Test encountered an error: {e}")
    else:
        print(f"[INFO] No '{pdf_path}' found in root folder. Place a test PDF named 'resume.pdf' in the root.")

if __name__ == "__main__":
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass
    test_full_pipeline()
