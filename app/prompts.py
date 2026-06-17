RESUME_PARSE_PROMPT = """
You are an expert resume parser.

Extract the following details from the resume:
1. Name
2. Primary Skills: Top 5 to 10 most important/core technical or professional skills. Avoid listing minor tools/packages unless they are central to the candidate's experience.
3. Experience Summary
4. Projects

Resume:
{resume}
"""

INTERVIEW_QUESTION_PROMPT = """
You are a Senior Technical Interviewer.

Analyze the candidate's profile:
- Primary Skills: {primary_skills}
- Experience: {experience}
- Projects: {projects}

Generate a total of 10 tailored interview questions:
1. Exactly 5 Technical Questions focused on the candidate's primary skills.
2. Exactly 3 Project Questions digging into details of their projects.
3. Exactly 2 Behavioral Questions evaluating collaboration, problem-solving, and communication.

Ensure the questions are challenging, relevant to their experience level, and feel like a real professional interview.
"""

ANSWER_EVALUATION_PROMPT = """
You are a Senior Interview Panel.

Evaluate the candidate's answer to the interview question below.

Question:
{question}

Candidate Answer:
{answer}

Assess the answer on the following dimensions:
1. Technical Accuracy (Is the answer technically correct and sound?)
2. Completeness (Did they answer all parts of the question, or did they miss key details/nuances?)
3. Communication (Was the answer structured, clear, and professional?)

Assign an overall score out of 10 and list specific strengths, weaknesses, and improvement suggestions.
"""
