"""
Resume parsing utilities using pdfplumber, python-docx, PyPDF2, spaCy, and regex.
"""
import re
from pathlib import Path

from .skill_dictionary import (
    ALL_SKILLS,
    CERTIFICATION_KEYWORDS,
    DEGREE_KEYWORDS,
    INTERNSHIP_KEYWORDS,
    PROJECT_KEYWORDS,
    SKILL_ALIASES,
)

# Lazy-load spaCy model
_nlp = None


def get_nlp():
    """Return spaCy model if installed; otherwise use regex fallbacks."""
    global _nlp
    if _nlp is None:
        try:
            import spacy
            _nlp = spacy.load('en_core_web_sm')
        except Exception:
            _nlp = False
    return _nlp if _nlp else None


def extract_text_from_pdf(file_path):
    """Extract text from PDF using pdfplumber with PyPDF2 fallback."""
    text = ''
    try:
        import pdfplumber
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + '\n'
    except Exception:
        pass

    if not text.strip():
        try:
            from PyPDF2 import PdfReader
            reader = PdfReader(file_path)
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + '\n'
        except Exception:
            pass

    return text


def extract_text_from_docx(file_path):
    """Extract text from DOCX file."""
    from docx import Document
    doc = Document(file_path)
    paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                if cell.text.strip():
                    paragraphs.append(cell.text)
    return '\n'.join(paragraphs)


def extract_text_from_resume(file_path):
    """Extract raw text from resume file based on extension."""
    path = Path(file_path)
    ext = path.suffix.lower()
    if ext == '.pdf':
        return extract_text_from_pdf(file_path)
    if ext in ('.docx', '.doc'):
        return extract_text_from_docx(file_path)
    return ''


def extract_email(text):
    match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', text)
    return match.group(0) if match else ''


def extract_phone(text):
    patterns = [
        r'\+?\d{1,3}[-.\s]?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}',
        r'\b\d{10}\b',
        r'\b\d{5}[-.\s]?\d{5}\b',
    ]
    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            return match.group(0).strip()
    return ''


def extract_name(text):
    """Extract candidate name using spaCy NER or first line heuristic."""
    nlp = get_nlp()
    if nlp:
        lines = [l.strip() for l in text.split('\n') if l.strip()]
        for line in lines[:5]:
            doc = nlp(line)
            for ent in doc.ents:
                if ent.label_ == 'PERSON' and len(ent.text.split()) <= 4:
                    return ent.text.strip()

    lines = [l.strip() for l in text.split('\n') if l.strip()]
    for line in lines[:3]:
        if not re.search(r'@|http|www\.|resume|curriculum', line, re.I):
            if re.match(r'^[A-Za-z][A-Za-z\s\.]{2,40}$', line):
                return line
    return ''


def extract_degree(text):
    for keyword in DEGREE_KEYWORDS:
        if keyword.lower() in text.lower():
            pattern = rf'({re.escape(keyword)}[^.\n]{{0,80}})'
            match = re.search(pattern, text, re.I)
            if match:
                return match.group(1).strip()
            return keyword
    return ''


def extract_college(text):
    patterns = [
        r'(?:University|Institute|College|IIT|NIT|IIIT)[^.\n]{0,80}',
        r'[A-Z][A-Za-z\s]+(?:University|Institute|College)',
    ]
    for pattern in patterns:
        match = re.search(pattern, text, re.I)
        if match:
            return match.group(0).strip()[:120]
    return ''


def extract_graduation_year(text):
    patterns = [
        r'(?:graduat(?:ed|ion|e)|pass(?:ed|ing|out)|expected|year)[:\s]*(\d{4})',
        r'\b(20(?:1[5-9]|2[0-9]))\b',
        r'\b(19(?:9[0-9]|8[0-9]))\b',
    ]
    years = []
    for pattern in patterns:
        for match in re.finditer(pattern, text, re.I):
            year = int(match.group(1))
            if 1980 <= year <= 2035:
                years.append(year)
    return str(max(years)) if years else ''


def extract_skills(text):
    """Extract technical skills using dictionary matching and aliases."""
    text_lower = text.lower()
    found_skills = set()

    for skill in ALL_SKILLS:
        pattern = rf'\b{re.escape(skill.lower())}\b'
        if re.search(pattern, text_lower):
            found_skills.add(skill)

    for alias, canonical in SKILL_ALIASES.items():
        pattern = rf'\b{re.escape(alias.lower())}\b'
        if re.search(pattern, text_lower):
            found_skills.add(canonical)

    return sorted(found_skills)


def extract_section_items(text, keywords, max_items=10):
    """Extract bullet points or lines related to a section keyword."""
    items = []
    lines = text.split('\n')
    in_section = False

    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        lower = stripped.lower()
        if any(kw.lower() in lower for kw in keywords) and len(stripped) < 60:
            in_section = True
            continue
        if in_section:
            if re.match(r'^[A-Z][A-Za-z\s/&]+:?\s*$', stripped) and len(stripped) < 40:
                break
            if stripped.startswith(('-', '•', '*', '●')) or re.match(r'^\d+[\.\)]', stripped):
                item = re.sub(r'^[-•*●\d\.\)\s]+', '', stripped).strip()
                if item and len(item) > 5:
                    items.append(item[:200])
            elif len(items) > 0 and len(stripped) > 10:
                items.append(stripped[:200])

    if not items:
        for line in lines:
            stripped = line.strip()
            lower = stripped.lower()
            if any(kw.lower() in lower for kw in keywords):
                if len(stripped) > 15 and stripped not in items:
                    items.append(stripped[:200])

    return items[:max_items]


def extract_certifications(text):
    return extract_section_items(text, CERTIFICATION_KEYWORDS)


def extract_projects(text):
    return extract_section_items(text, PROJECT_KEYWORDS)


def extract_internships(text):
    return extract_section_items(text, INTERNSHIP_KEYWORDS)


def parse_resume(file_path):
    """
    Full resume parsing pipeline.
    Returns a dictionary with all extracted information.
    """
    text = extract_text_from_resume(file_path)
    if not text.strip():
        return {
            'raw_text': '',
            'name': '',
            'email': '',
            'phone': '',
            'degree': '',
            'college': '',
            'graduation_year': '',
            'skills': [],
            'certifications': [],
            'projects': [],
            'internships': [],
        }

    return {
        'raw_text': text,
        'name': extract_name(text),
        'email': extract_email(text),
        'phone': extract_phone(text),
        'degree': extract_degree(text),
        'college': extract_college(text),
        'graduation_year': extract_graduation_year(text),
        'skills': extract_skills(text),
        'certifications': extract_certifications(text),
        'projects': extract_projects(text),
        'internships': extract_internships(text),
    }
