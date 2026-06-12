"""Generate sample DOCX resume for testing."""
from pathlib import Path
from docx import Document

def create_sample():
    doc = Document()
    doc.add_heading('John Doe', 0)
    doc.add_paragraph('john.doe@email.com | +91 9876543210')
    doc.add_heading('Education', level=1)
    doc.add_paragraph('B.Tech in Computer Science and Engineering')
    doc.add_paragraph('Indian Institute of Technology, Delhi | Graduation: 2026')
    doc.add_heading('Technical Skills', level=1)
    doc.add_paragraph('Python, Java, JavaScript, SQL, MongoDB, Machine Learning, Deep Learning, TensorFlow, NLP, HTML, CSS, React, Django, AWS, Docker, Git, Linux, Pandas, NumPy')
    doc.add_heading('Projects', level=1)
    doc.add_paragraph('- ML sentiment analysis using Python and NLP')
    doc.add_paragraph('- Full stack e-commerce app with Django and React')
    doc.add_heading('Internships', level=1)
    doc.add_paragraph('Software Engineering Intern at TechCorp (2025)')
    doc.add_heading('Certifications', level=1)
    doc.add_paragraph('AWS Cloud Practitioner, ML Specialization - Coursera')
    out = Path(__file__).parent / 'sample_resume.docx'
    doc.save(out)
    print(f'Created {out}')

if __name__ == '__main__':
    create_sample()
