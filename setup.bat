@echo off
echo SkillGraph AI Setup
py -3.11 -m venv venv
call venv\Scripts\activate
py -m pip install --upgrade pip
py -m pip install -r requirements-minimal.txt
py manage.py migrate
py manage.py seed_careers
py sample_resumes\create_sample_docx.py
echo Setup complete! Run: py manage.py runserver
echo Optional: py -m pip install spacy ^&^& py -m spacy download en_core_web_sm
