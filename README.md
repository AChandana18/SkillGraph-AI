# SkillGraph AI

**A Dynamic Skill Gap Analysis and Career Roadmap Generation System for Engineering Students**

## Overview

SkillGraph AI is a Django web application that helps engineering students:
- Upload resumes (PDF/DOCX) and extract skills automatically
- Get top 3 career recommendations via rule-based matching
- Analyze skill gaps with priority levels
- Generate personalized learning roadmaps
- Track learning progress with dynamic completion updates
- Visualize data on an interactive dashboard with Chart.js

## Technology Stack

| Layer | Technologies |
|-------|-------------|
| Backend | Django, Django ORM |
| Frontend | HTML5, CSS3, Bootstrap 5, JavaScript |
| Database | SQLite |
| Resume Parsing | pdfplumber, python-docx, PyPDF2 |
| NLP | spaCy, Regular Expressions |
| Charts | Chart.js |
| Reports | ReportLab |

## Project Structure

```
SkillGraphAI/
├── manage.py
├── SkillGraphAI/          # Project settings
├── accounts/              # Authentication & UserProfile
├── resumes/               # Resume upload & parsing
├── careers/               # Career recommendations & skill gap
├── roadmap/               # Career roadmap stages
├── tracker/               # Learning progress tracking
├── dashboard/             # Main dashboard with charts
├── templates/             # HTML templates
├── static/                # CSS & assets
├── media/                 # Uploaded resumes
├── sample_resumes/        # Test resume files
└── requirements.txt
```

## Setup Instructions

### 1. Prerequisites
- Python 3.10+
- pip

### 2. Create Virtual Environment

```bash
cd SkillGraphAI
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Install Dependencies

**Always use `py` on Windows** (not `python` or bare `pip`):

```powershell
py -m pip install --upgrade pip
py -m pip install -r requirements-minimal.txt
```

If you have enough disk space (~500 MB free), install full NLP support:

```powershell
py -m pip install -r requirements.txt
py -m spacy download en_core_web_sm
```

> **Note:** The app works without spaCy — resume parsing uses regex fallbacks for name extraction.

### 4. Database Setup

```powershell
py manage.py migrate
py manage.py seed_careers
py manage.py createsuperuser
```

### 5. Generate Sample Resume (Optional)

```powershell
py sample_resumes\create_sample_docx.py
```

### 6. Run Development Server

```powershell
py manage.py runserver
```

Open **http://127.0.0.1:8000/** in your browser.

## User Workflow

1. **Register** → Create account with branch, year, CGPA
2. **Login** → Access authenticated dashboard
3. **Upload Resume** → PDF or DOCX file parsed automatically
4. **View Recommendations** → Top 3 careers with match percentages
5. **Select Career** → Triggers job matching, skill gap, and roadmap
6. **Skill Gap Analysis** → View missing skills by priority; download PDF report
7. **Career Roadmap** → Sequential learning stages with projects & certifications
8. **Learning Tracker** → Update status (Not Started / In Progress / Completed)
9. **Dashboard** → View charts for career match, progress, and skill distribution

## Career Match Formula

```
Career Match % = (Matching Skills / Total Required Skills) × 100
```

## Predefined Careers

- Data Scientist
- AI/ML Engineer
- Software Engineer
- Full Stack Developer
- Cloud Engineer
- Cybersecurity Analyst

## Admin Panel

Access at `/admin/` after creating a superuser to manage careers, skills, and user data.

## Demo Credentials

Create your own account via the registration page, or use the superuser account.

## B.Tech RP-1 Project

This project demonstrates:
- Full-stack web development with Django
- NLP-based resume parsing
- Rule-based recommendation systems
- Data visualization with Chart.js
- PDF report generation with ReportLab
- Modular Django app architecture

## Troubleshooting

### `No space left on device` during pip install

1. Free disk space on `C:` (need at least **200 MB** for minimal install).
2. Clear pip cache: `py -m pip cache purge` (can free several GB).
3. Use minimal requirements: `py -m pip install -r requirements-minimal.txt`

### `Python was not found`

Use the Windows Python launcher instead:

```powershell
py --version          # should show 3.11
py manage.py runserver
```

Do **not** use bare `pip` — it may target Python 3.10. Always use:

```powershell
py -m pip install <package>
```

### `No module named spacy`

spaCy is optional. Install only if you need enhanced name extraction:

```powershell
py -m pip install spacy
py -m spacy download en_core_web_sm
```

## License

Academic project — for educational and demonstration purposes.
