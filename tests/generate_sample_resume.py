import os
import sys

# Set up python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from reportlab.pdfgen import canvas
except ImportError:
    print("ReportLab is not installed yet. Please run this script after requirements are installed.")
    sys.exit(1)

def create_resume_pdf(filename="resume.pdf"):
    c = canvas.Canvas(filename)
    
    # Title / Name
    c.setFont("Helvetica-Bold", 24)
    c.drawString(50, 750, "Dharshanick M")
    
    # Contact Info
    c.setFont("Helvetica", 10)
    c.drawString(50, 730, "Email: dharshanick@example.com | GitHub: github.com/dharshanick | Mobile: +1234567890")
    
    c.setStrokeColorRGB(0.7, 0.7, 0.7)
    c.line(50, 715, 550, 715)
    
    # Experience Summary
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, 690, "Professional Summary")
    c.setFont("Helvetica", 10)
    c.drawString(50, 675, "Detail-oriented Software Engineer with 2 years of experience specializing in AI application development,")
    c.drawString(50, 660, "RAG (Retrieval-Augmented Generation), and cloud architectures.")
    
    # Skills
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, 630, "Technical Skills")
    c.setFont("Helvetica", 10)
    c.drawString(50, 615, "Languages & Frameworks: Python, LangChain, Streamlit, Pydantic, Fast API, SQL")
    c.drawString(50, 600, "Cloud & DevOps: AWS (EC2, S3, RDS), Docker, Kubernetes, Git, CI/CD")
    
    # Experience Details
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, 560, "Work Experience")
    c.setFont("Helvetica-Bold", 11)
    c.drawString(50, 545, "AI Systems Developer - TechCorp Solutions")
    c.setFont("Helvetica-Oblique", 9)
    c.drawString(450, 545, "June 2024 - Present")
    c.setFont("Helvetica", 10)
    c.drawString(50, 530, "- Built intelligent search query planners using LangChain that increased search precision by 35%.")
    c.drawString(50, 515, "- Set up Vector Databases and automated ingestion pipelines for document-based QA systems.")
    c.drawString(50, 500, "- Collaborated with DevOps to containerize systems using Docker and deploy to AWS ECS.")
    
    # Projects
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, 460, "Projects")
    c.setFont("Helvetica-Bold", 11)
    c.drawString(50, 445, "Agentic AI for Investment Banking Research")
    c.setFont("Helvetica", 10)
    c.drawString(50, 430, "- Designed a multi-agent system analyzing financial reports and summarizing market trends.")
    c.drawString(50, 415, "- Leveraged Gemini models with strict Pydantic parsing to output standardized structured metrics.")
    
    c.save()
    print(f"[SUCCESS] Created sample PDF resume: '{filename}'")

if __name__ == "__main__":
    create_resume_pdf()
