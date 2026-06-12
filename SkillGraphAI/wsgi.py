"""
WSGI config for SkillGraph AI project.
"""
import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'SkillGraphAI.settings')

application = get_wsgi_application()
