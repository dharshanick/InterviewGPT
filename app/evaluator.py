from app.chains import get_llm
from app.prompts import ANSWER_EVALUATION_PROMPT
from app.schemas import EvaluationResult
from langchain_core.prompts import PromptTemplate

def evaluate_answer(question: str, answer: str) -> EvaluationResult:
    """
    Evaluates the candidate's answer to a specific question on accuracy, completeness,
    and communication, returning a structured score and critique.
    """
    llm = get_llm(temperature=0.0)  # Temperature 0.0 for consistent grading
    structured_llm = llm.with_structured_output(EvaluationResult)
    
    prompt_template = PromptTemplate.from_template(ANSWER_EVALUATION_PROMPT)
    chain = prompt_template | structured_llm
    
    result = chain.invoke({
        "question": question,
        "answer": answer
    })
    
    return result
