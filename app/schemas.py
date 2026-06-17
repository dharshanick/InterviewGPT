from pydantic import BaseModel, Field
from typing import List

class ResumeData(BaseModel):
    name: str = Field(description="The full name of the candidate")
    primary_skills: List[str] = Field(description="Top 5 to 10 most important technical or professional skills extracted from the resume")
    experience: str = Field(description="Candidate's years of experience or a summary of experience")
    projects: List[str] = Field(description="A list of project names or short project summaries mentioned in the resume")

class InterviewQuestions(BaseModel):
    technical: List[str] = Field(description="Exactly 5 technical interview questions focused on the candidate's primary skills")
    project: List[str] = Field(description="Exactly 3 interview questions digging into the details of the candidate's projects")
    behavioral: List[str] = Field(description="Exactly 2 behavioral interview questions assessing collaboration, problem-solving, and communication")

class EvaluationResult(BaseModel):
    score: int = Field(description="An integer score between 0 and 10 evaluating the candidate's answer")
    strengths: List[str] = Field(description="List of strengths identified in the answer")
    weaknesses: List[str] = Field(description="List of gaps or weaknesses in the answer")
    suggestions: List[str] = Field(description="Specific actionable recommendations for improvement")
